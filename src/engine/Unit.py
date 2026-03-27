import Level as _Level
import Spell as _Spell
from Level import TEAM_ENEMY, TEAM_PLAYER, ITEM_SLOT_AMULET, tween_color
from Buff import Buff, BUFF_TYPE_PASSIVE, BUFF_TYPE_CURSE, BUFF_TYPE_BLESS, Stun, Silence, FearBuff, BlindBuff, ChannelBuff, ABORT_BUFF_APPLY, STACK_NONE, STACK_DURATION, STACK_REPLACE, STACK_TYPE_TRANSFORM
from Event import EventOnPass, EventOnBuffApply, EventOnBuffRemove, EventOnDeath, EventOnUnitAdded
from Item import MoveAction, CastAction, PassAction, StunnedAction, Sprite
from Geometry import Point, distance
from Color import Color
from collections import defaultdict
import random
import math
import logging
import tcod as libtcod

class Unit(object):

	def __init__(self):
		self.sprite = Sprite('?', Color(255, 0, 125))
		self.is_player_controlled = False
		self.max_hp = 1
		self.cur_hp = 0
		self.shields = 0
		self.clarity = 0
		self.spells = []
		self.name = "Unnamed"
		self.description = "Undescribed"
		self.mana = 0
		self.resists = defaultdict(lambda : 0)
		self.cool_downs = {}
		self.buffs = []
		self.tags = []
		self.items = []
		self.team = TEAM_ENEMY
		self.stationary = False
		self.bg_color = None
		self.flying = False

		self.glow = self.iter_buff_glow()
		self.turns_to_death = None
		self.gold = 0

		self.moves_per_turn = 1
		self.moves_left = 0

		self.spell_bonuses = defaultdict(lambda : defaultdict(lambda: 0))
		self.global_bonuses = defaultdict(lambda: 0)
		self.tag_bonuses = defaultdict(lambda : defaultdict(lambda: 0))
		
		self.spell_bonuses_pct = defaultdict(lambda : defaultdict(lambda: 0))
		self.global_bonuses_pct = defaultdict(lambda: 0)
		self.tag_bonuses_pct = defaultdict(lambda : defaultdict(lambda: 0))

		self.Anim = None
		self.Transform_Anim = None

		self.is_boss = False
		self.is_lair = False
		self.asset_name = None
		self.transform_asset = None

		self.killed = False

		self.debuff_immune = False
		self.buff_immune = False

		self.is_coward = False

		# The spell or buff which summoned this unit
		self.source = None

		self.stack_max = None

		# Does this unit get clarity after being stunned
		self.gets_clarity = False

		# Track whether the unit has been spawned yet- useful for making mutators only apply onces
		self.ever_spawned = False

		# The unit this unit spawned from- for bestiary completion
		self.parent = None

		self.asset = None

		# for 3x3, 5x5, 7x7 units
		# Use radius so that unit.x and unit.y give the unit's center
		self.radius = 0

		self.outline_color = None
		self.recolor_primary = None

		self.equipment = {}
		self.trinkets = []

		self.last_action = None

		self.burrowing = False

		self.boss_modifier = None

		self.melee_spell = None # Autospell to cast when the player melees something.  Only used by elephant form but could bring back flaming sword or something.

		self.quick_cast_used = False

	def __getstate__(self):
		state = self.__dict__.copy()
		state['Anim'] = None
		state['Transform_Anim'] = None
		state['glow'] = None
		return state

	def iter_occupied_points(self):
		for i in range(-self.radius, self.radius+1):
			for j in range(-self.radius, self.radius+1):
				yield Point(self.x + i, self.y + j)

	def get_asset_name(self):
		if self.asset_name:
			name = self.asset_name
		else:
			name = self.name.lower().replace(' ', '_')
		return name

	def get_stat(self, base, spell, attr):
		# Range for self targeted or melee spells does not change
		if attr == 'range' and spell.range < 2:
			return spell.range

		bonus_total = 0
		pct_total = 100.0

		# Accumulate spell specific bonus
		bonus_total += self.spell_bonuses[type(spell)].get(attr, 0)
		pct_total += self.spell_bonuses_pct[type(spell)].get(attr, 0)

		# Accumulate tag bonuses
		for tag in spell.tags:
			bonus_total += self.tag_bonuses[tag].get(attr, 0)
			pct_total += self.tag_bonuses_pct[tag].get(attr, 0)

		# Accumulate global bonus
		bonus_total += self.global_bonuses.get(attr, 0)
		pct_total += self.global_bonuses_pct.get(attr, 0)

		isint = type(base) == int

		value = base * (pct_total / 100.0) + bonus_total
		if isint:
			value = int(math.ceil(value))

		# Cap things at 0- or at 1, in the case of range or duration, as those function poorly when zeroed	
		value = max(value, 0)
		if attr in ['range', 'duration']:
			value = max(value, 1)

		return value

	def equip(self, item):
		assert(item.slot >= 0)

		# TEMP: all items stack.  Lets try it out.
		if item.slot != ITEM_SLOT_AMULET:
			to_replace = self.equipment.get(item.slot)
			if to_replace:
				self.unequip(to_replace)

			self.equipment[item.slot] = item
		else:
			self.trinkets.append(item)

		self.apply_buff(item)

		# Instantly proc on unit added self triggers
		if EventOnUnitAdded in item.owner_triggers:
			evt = EventOnUnitAdded(self)
			item.owner_triggers[EventOnUnitAdded](None)


	def unequip(self, item):
		if item.slot != ITEM_SLOT_AMULET:
			self.equipment[item.slot] = None
		else:
			self.trinkets.remove(item)
			
		self.remove_buff(item)

		# TODO- Find a tile without a prop?  Generally unequip comes after a prop is destroyed anyways so its generally ok?
		import Prop as _Prop
		self.level.add_prop(_Prop.EquipPickup(item), self.x, self.y)


	def add_item(self, item):
		existing = [i for i in self.items if i.name == item.name]
		if existing:
			existing[0].quantity += 1
		else:
			if item.spell:
				item.spell.caster = self
				item.spell.owner = self
			self.items.append(item)

	def remove_item(self, item):
		item = [i for i in self.items if i.name == item.name][0]
		item.quantity -= 1
		if item.quantity == 0:
			self.items.remove(item)

	def get_skills(self):
		return sorted((b for b in self.buffs if b.buff_type == BUFF_TYPE_PASSIVE and b.prereq == None), key=lambda b: b.name)

	def try_enter(self, other):
		return False

	def pre_advance(self):
		self.quick_cast_used = False
		
		# Pre turn effects
		self.cool_downs = { spell : (cooldown - 1) for (spell, cooldown) in self.cool_downs.items() if cooldown > 1}

		for b in self.buffs:
			b.on_pre_advance()

	def advance(self, orders=None):
	
		can_act = True
		for b in self.buffs:
			if not b.on_attempt_advance():
				can_act = False
				if self.is_player_controlled:
					stun_duration = 1 if not isinstance(self.last_action, StunnedAction) else self.last_action.duration + 1
					self.last_action = StunnedAction(b, stun_duration)
					self.level.requested_action = None
					self.level.combat_log.debug("[Wizard:wizard] is %s" % b.name)

		if can_act:
			# Take an action
			if not self.is_player_controlled:
				action = self.get_ai_action()
			else:
				action = self.level.requested_action
				self.level.requested_action = None
				self.last_action = action
				
			logging.debug("%s will %s" % (self, action))
			assert(action is not None)

			if isinstance(action, MoveAction):
				if self.is_player_controlled:
					self.level.combat_log.debug("[Wizard:wizard] takes a step")
				self.level.act_move(self, action.x, action.y)
			elif isinstance(action, CastAction):
				self.level.act_cast(self, action.spell, action.x, action.y)
				if action.spell.get_stat('quick_cast') and not self.quick_cast_used:
					self.quick_cast_used = True
					return False
			elif isinstance(action, PassAction):
				if self.is_player_controlled:
					self.level.combat_log.debug("[Wizard:wizard] stands still")
				self.level.event_manager.raise_event(EventOnPass(self), self)


		self.try_dismiss_ally()

		# TODO- post turn effects
		# TODO- return False if a non turn consuming action was taken
		return True

	def try_dismiss_ally(self):
		# dont dismiss in tests ect
		if not self.level.player_unit:
			return

		if not any(_Level.are_hostile(self.level.player_unit, u) for u in self.level.units):
			if not self.is_player_controlled:
				if random.random() < .2:
					self.kill(trigger_death_event=False)
					self.level.show_effect(self.x, self.y, _Level.Tags.Translocation)

	def advance_buffs(self):
		# Advance buffs after the character.
		# This way poison burning ect can be cured before they kill you, and lightning form doesnt glow when you cant actually use it.
		# Copy the list before iteration since we advance could modify the list
		for buff in list(self.buffs):
			buff.advance()

		# Do this here so that buffs advance N turns on creatures meant to live N turns
		if self.turns_to_death is not None:
			self.turns_to_death -= 1
			if self.turns_to_death <= 0 and self.is_alive():
				self.kill()
				self.level.show_effect(self.x, self.y, _Level.Tags.Translocation)

	def is_blind(self):
		return self.has_buff(BlindBuff)

	def is_stunned(self):
		# Skip action if stunned, but advance buffs first.
		for b in self.buffs:
			if isinstance(b, Stun):
				return True
		
		return False

	def is_silenced(self):
		# Cannot cast spells if silenced
		for b in self.buffs:
			if isinstance(b, Silence):
				return True

		return False

	def anim_is_frozen(self):
		for b in self.buffs:
			if b.freeze_animation:
				return True
		return False

	def can_harm(self, other):
		for s in self.spells:
			if not hasattr(s, 'damage_type'):
				return True
			if isinstance(s.damage_type, list):
				for d in s.damage_type:
					if other.resists[d] < 100:
						return True
			else:
				if other.resists[s.damage_type] < 100:
					return True
		return False

	def get_ai_action(self):
		
		assert(not self.is_player_controlled)
		assert(self.is_alive())
		assert(not self.killed)

		# For now always channel if you can
		if self.has_buff(ChannelBuff):
			b = self.get_buff(ChannelBuff)

			if b.channel_check:
				if b.channel_check(b.spell_target):
					return PassAction()
				else:
					# If should not channel, keep going to decide on action
					pass
			else:
				# If no channel check exists, default to continue channeling
				return PassAction()

		for spell in self.spells:
			if not spell.can_pay_costs():
				continue

			spell_target = spell.get_ai_target()
			if spell_target and not spell.can_cast(spell_target.x, spell_target.y):
				# Should not happen ever but sadly it does alot
				target_unit = self.level.get_unit_at(spell_target.x, spell_target.y)
				if target_unit:
					target_str = target_unit.name
					if target_unit == self:
						target_str = 'self'
				else:
					target_str = "empty tile"
				print("%s wants to cast %s on invalid target (%s)" % (self.name, spell.name, target_str))
				continue
			if spell_target:
				return CastAction(spell, spell_target.x, spell_target.y)

		# Stationary monsters pass if they cant cast
		if self.stationary:
			return PassAction()

		# Currently select targets via controller
		if not self.is_coward:
			possible_movement_targets = [u for u in self.level.units if self.level.are_hostile(self, u) and u.turns_to_death is None and self.can_harm(u)]

			# Non flying monsters will not move towards flyers over chasms
			if not self.flying:
				possible_movement_targets = [u for u in possible_movement_targets if self.level.tiles[u.x][u.y].can_walk]

			# The player is always prioritized if possible
			if any(u.is_player_controlled for u in possible_movement_targets):
				possible_movement_targets = [u for u in possible_movement_targets if u.is_player_controlled]

		# Cowards move away from closest enemy, swapping if neccecary
		else:
			p = self.get_flee_target()
			if p:
				return MoveAction(p.x, p.y)
			else:
				possible_movement_targets = None

		if not possible_movement_targets:

			# Move randomly if there are no enemies in the level
			possible_movement_targets = [p for p in self.level.get_adjacent_points(Point(self.x, self.y), check_unit=True, filter_walkable=False) if self.level.can_stand(p.x, p.y, self)]
			if not possible_movement_targets:
				return PassAction()
			else:
				p = random.choice(possible_movement_targets)
				return MoveAction(p.x, p.y)

		target = min(possible_movement_targets, key = lambda t: distance(Point(self.x, self.y), Point(t.x, t.y)))

		if distance(Point(target.x, target.y), Point(self.x, self.y)) >= 2:
			path = self.level.find_path(Point(self.x, self.y), Point(target.x, target.y), self)

			if path:
				if libtcod.path_size(path) > 0:
					x, y = libtcod.path_get(path, 0)
					if self.level.can_move(self, x, y):
						return MoveAction(x, y)

				libtcod.path_delete(path)

		# If you cant do anything then pass
		return PassAction()

	def is_fleeing(self):
		return self.is_coward or self.has_buff(FearBuff)

	def get_flee_target(self):

		# Try to find 
		enemies = [u for u in self.level.units if _Level.are_hostile(self, u)]
		if enemies:
			enemies.sort(key = lambda u: distance(self, u))
			closest = enemies[0]

			def can_flee_to(p):
				
				# Must be able to walk on the tile
				if not self.level.can_stand(p.x, p.y, self, check_unit=False):
					return False

				# 3x3s cannot swap
				if self.radius > 0:
					if not self.level.can_stand(p.x, p.y, self, check_unit=True):
						return False

				unit = self.level.get_unit_at(p.x, p.y)

				# Dont block yourself (aka for 3x3s)
				if unit == self:
					unit = None

				if unit and _Level.are_hostile(self, unit):
					return False
				# Don't let cowards continually swap with each other- looks like no one is moving at all when that happens
				# TODO- also look at fear buff?
				if unit and unit.is_fleeing():
					return False
				# Don't flee through a player, its confusing
				if unit and unit.is_player_controlled:
					return False
				# Don't swap with stationary units
				if unit and unit.stationary:
					return False
				# Cannot swap with 3x3s
				if unit and unit.radius:
					return False
				# If there is a unit, *it* must be able to walk on the tile I am currently on
				if unit and not self.level.can_stand(self.x, self.y, unit, check_unit=False):
					return False
				return True

			best_flee_points = [p for p in self.level.get_adjacent_points(self, filter_walkable=False) if can_flee_to(p)]

			if best_flee_points:
				best_flee_points.sort(key = lambda p: distance(p, closest), reverse=True)

				best_dist = distance(best_flee_points[0], closest)
				best_flee_points = [p for p in best_flee_points if distance(p, closest) >= best_dist]

				p = random.choice(best_flee_points)
				return p

		# If there are no enemies, or if none of the flee points are movable, return None		
		return None

	def is_alive(self):
		return self.cur_hp > 0 and not self.killed

	def add_spell(self, spell, prepend=False):

		# Avoid having two duplicately named spells since they basically count as the same spell
		existing = [s for s in self.spells if s.name == spell.name]
		if existing:
			return

		for buff in self.buffs:
			if buff.applied:
				buff.on_add_spell(spell)

		spell.caster = self
		spell.owner = self
		spell.cur_charges = spell.get_stat('max_charges')
		
		if not prepend:
			self.spells.append(spell)
		else:
			self.spells.insert(0, spell)

	def remove_spell(self, spell):
		# Remove spell by name, dont worry about pointer address
		self.spells = [s for s in self.spells if s.name != spell.name]

		# Do not None the caster because the spell might be currently queued
		#spell.caster = None
		
		for buff in self.buffs:
			if buff.applied:
				buff.on_remove_spell(spell)

	def apply_buff(self, buff, duration=0):
		assert(isinstance(buff, Buff))

		# If we call this method before adding the monster to the level just add the buff to the list and we will call this again later
		if not hasattr(self, 'level'):
			self.buffs.append(buff)
			return
		
		# Do not apply buffs to dead units
		if not self.is_alive():
			return

		if self.clarity > 0 and buff.buff_type == BUFF_TYPE_CURSE:
			self.clarity -= 1
			return

		if not buff.on_attempt_apply(self):
			return	

		if buff.buff_type == BUFF_TYPE_CURSE and self.debuff_immune:
			return
		if buff.buff_type == BUFF_TYPE_BLESS and self.buff_immune:
			return

		#assert(self.level)
		# For now unstackable = stack_type stack duration

		# Do not refresh stuns or silences on clarity havers
		# Otherwise they can get stunlocked by anything with 2 or more duration
		# Which defeats the purpose of clarity
		if self.gets_clarity and isinstance(buff, Stun) and self.is_stunned():
			return
		if self.gets_clarity and isinstance(buff, Silence) and self.is_silenced():
			return

		def same_buff(b1, b2):
			return b1.name == b2.name and type(b1) == type(b2)

		existing = [b for b in self.buffs if same_buff(b, buff)]
		if existing:

			if buff.stack_type == STACK_NONE:
				existing[0].turns_left = max(duration, existing[0].turns_left)
				return
			elif buff.stack_type == STACK_DURATION:
				existing[0].turns_left += duration
				return
			elif buff.stack_type == STACK_REPLACE:
				self.remove_buff(existing[0])
				# And continue to add this one

		if buff.stack_type == STACK_TYPE_TRANSFORM:
			existing = [b for b in self.buffs if b != buff and b.stack_type == STACK_TYPE_TRANSFORM]
			if existing:
				self.remove_buff(existing[0])

		assert(isinstance(buff, Buff))
		buff.turns_left = duration
		
		self.buffs.append(buff)
		result = buff.apply(self)
		if result == ABORT_BUFF_APPLY:
			self.buffs.remove(buff)
			return

		if buff.show_effect:
			if buff.buff_type == BUFF_TYPE_BLESS:
				if self.buff_immune:
					return
				self.level.show_effect(self.x, self.y, _Level.Tags.Buff_Apply, buff.color)
			if buff.buff_type == BUFF_TYPE_CURSE:
				if self.debuff_immune:
					return
				self.level.show_effect(self.x, self.y, _Level.Tags.Debuff_Apply, buff.color)

			if buff.buff_type in (BUFF_TYPE_BLESS, BUFF_TYPE_CURSE):
				if self.level.player_unit:
					unit_log_color = 'wizard' if self.is_player_controlled else 'ally' if not _Level.are_hostile(self, self.level.player_unit) else 'enemy' 
				else:
					unit_log_color = 'enemy'
				self.level.combat_log.debug("%s applied to [%s:%s] for [%d_turns:duration]" % (buff.name, self.name.replace(' ', '_'), unit_log_color, duration))

		self.level.event_manager.raise_event(EventOnBuffApply(buff, self), self)

	def remove_buff(self, buff):

		if buff not in self.buffs:
			return
		if not buff.applied:
			return

		self.buffs.remove(buff)
		buff.unapply()

		self.level.event_manager.raise_event(EventOnBuffRemove(buff, self), self)

	def remove_buffs(self, buff_class):
		to_remove = [b for b in self.buffs if isinstance(b, buff_class)]
		for b in to_remove:
			self.remove_buff(b)

	def has_buff(self, buff_class):
		for b in self.buffs:
			if isinstance(b, buff_class):
				return True
		return False

	def get_buff(self, buff_class):
		candidates = [b for b in self.buffs if isinstance(b, buff_class)]
		if candidates:
			return candidates[0]
		else:
			return None

	def get_buff_stacks(self, buff_class):
		return len([b for b in self.buffs if isinstance(b, buff_class)])

	def iter_buff_glow(self):
		glow_frames = 15
		wait_frames = 15
		while True:
			# TODO- cut glow short if buff is removed?
			buffs = list(self.buffs)

			for buff in buffs:
				if not buff.color:
					continue

				for color1, color2 in [(self.sprite.color, buff.color),
									   (buff.color, self.sprite.color)]:
					for i in range(glow_frames):
						glow_tween = i / float(glow_frames)
						yield tween_color(color1, color2, glow_tween)

			for i in range(wait_frames):
				yield self.sprite.color

	def steal_hp(self, amount, source):

		amount = min(self.cur_hp, amount)
		self.cur_hp -= amount
		
		self.event_manager.raise_event()

		if self.cur_hp <= 0:
			self.kill()

		self.level.show_effect(self.x, self.y, _Level.Tags.Blood)

		source_name = "%s %s" % (source.owner.name, source.name) if source.owner else source.name
		self.level.combat_log.debug("%s lost %d life from %s" % (self.name, amount, source_name))

		return amount

	def heal(self, amount, spell):
		if not self.is_alive():
			return 0

		return self.level.deal_damage(self.x, self.y, -amount, _Level.Tags.Heal, spell)

	def deal_damage(self, amount, damage_type, spell):
		if not self.is_alive():
			return 0
		return self.level.deal_damage(self.x, self.y, amount, damage_type, spell)

	def add_shields(self, shields):
		self.level.show_effect(self.x, self.y, _Level.Tags.Shield_Apply)
		self.shields += shields

		# Max 20 shields
		self.shields = min(self.shields, 20)

	def remove_shields(self, shields):
		if not self.shields:
			return

		self.level.show_effect(self.x, self.y, _Level.Tags.Shield_Expire)
		
		self.shields -= shields
		if self.shields < 0:
			self.shields = 0


	def can_teleport(self):
		return self.radius == 0

	def refresh(self):
		
		# Remove all temporary buffs and debuffs
		temp_buffs = [b for b in self.buffs if b.buff_type in [BUFF_TYPE_CURSE, BUFF_TYPE_BLESS]]
		for d in temp_buffs:
			self.remove_buff(d)

		self.cur_hp = self.max_hp

		for s in self.spells:
			s.cur_charges = s.get_stat('max_charges')

		self.shields = 0

		self.killed = False

	# Used by things other than the unit to make the unit cast a spell
	def get_spell(self, spell_class):
		spells = [s for s in self.spells if isinstance(s, spell_class)]
		if not spells:
			return None

		return spells[0]
		
	# Get the spell if it exists in the units spell list, make it up if it doesnt
	def get_or_make_spell(self, spell_class):
		spell = self.get_spell(spell_class)
		if spell:
			return spell

		spell = spell_class()
		spell.owner = self
		spell.caster = self
		return spell

	def kill(self, damage_event=None, trigger_death_event=True):
		# Sometimes you kill something twice, whatever.
		if self.killed:
			return

		# TODO- trigger on death events and such?
		if trigger_death_event:
			self.level.event_manager.raise_event(EventOnDeath(self, damage_event), self)
			if self.level.player_unit and self.level.player_unit != self:
				if _Level.are_hostile(self.level.player_unit, self):
					self.level.turn_summary.enemy_kill_counts[self.name] += 1
				else:
					self.level.turn_summary.ally_kill_counts[self.name] += 1
		self.level.remove_obj(self)
		self.cur_hp = 0
		self.killed = True
