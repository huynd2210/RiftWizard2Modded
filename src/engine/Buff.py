import Level as _Level
import Spell as _Spell
import Event as _Event
from Color import Color
from Geometry import Point
from collections import defaultdict
import math

BUFF_TYPE_PASSIVE = 0
BUFF_TYPE_BLESS = 1
BUFF_TYPE_CURSE = 2
BUFF_TYPE_ITEM = 3
BUFF_TYPE_NONE = -1

STACK_NONE = 0
STACK_DURATION = 1
STACK_INTENSITY = 2
STACK_REPLACE = 3
STACK_TYPE_TRANSFORM = 4

ABORT_BUFF_APPLY = 99

class Buff(object):

	def __init__(self):
		self.description = None
		self.owner_triggers = {}
		self.global_triggers = {}

		self.turns_left = 0
		self.color = None
		self.asset = None
		self.resists = defaultdict(lambda : 0)

		# source dtype -> dest dtype
		self.conversions = defaultdict(lambda : {})
		
		# Spell -> source dtype -> dest dtype
		self.spell_conversions = defaultdict(lambda : defaultdict (lambda : {}))

		self.spells = []
		self.stack_type = STACK_NONE

		self.owner = None

		self.applied = False
		self.name = "Unnamed buff"

		# self.spell_bonuses[spell][attr]
		self.spell_bonuses = defaultdict(lambda : defaultdict(lambda: 0))
		self.global_bonuses = defaultdict(lambda: 0)
		self.tag_bonuses = defaultdict(lambda : defaultdict(lambda: 0))

		self.spell_bonuses_pct = defaultdict(lambda : defaultdict(lambda: 0))
		self.global_bonuses_pct = defaultdict(lambda: 0)
		self.tag_bonuses_pct = defaultdict(lambda : defaultdict(lambda: 0))


		self.buff_type = BUFF_TYPE_BLESS
		self.show_effect = True

		self.freeze_animation = False

		self.transform_asset = None

		self.on_init()
		if self.conversions or self.spell_conversions:
			# For now- do not allow conversion AND global damage subscription
			# Perhaps later allow this by chaining the two functions together with functools or something
			assert _Event.EventOnPreDamaged not in self.global_triggers
			self.global_triggers[_Event.EventOnDamaged] = self.process_conversions

		# Do not allow setting of turns_left in on_init, since usually its an accidental overload of the term
		assert(self.turns_left == 0)

		self.prereq = None

	def can_threaten(self, x, y):
		return False

	def on_init(self):
		pass

	def on_applied(self, owner):
		pass

	def on_unapplied(self):
		pass

	# Rarely... but sometimes needed
	def on_pre_advance(self):
		pass

	def on_advance(self):
		pass

	def get_description(self):
		return self.description

	# Override to prevent the owner from advancing- ie for stun, or conditional stun
	def on_attempt_advance(self):
		return True

	# Override to prevent application in some circumstances- ie, not letting stun refresh on the player
	def on_attempt_apply(self, owner):
		return True

	def advance(self):
		
		self.on_advance()

		# Guard with if self.applied because advance might unapply (by for instance killing the owner)
		if self.applied:
			if self.turns_left > 0:
				self.turns_left -= 1
				if self.turns_left == 0:
					self.owner.remove_buff(self)

	def apply(self, owner):
		assert(not self.applied)
		self.owner = owner
		if self.on_applied(owner) == ABORT_BUFF_APPLY:
			return ABORT_BUFF_APPLY

		self.applied = True

		prev_max_charges = {spell: spell.get_stat('max_charges') for spell in self.owner.spells}

		event_manager = self.owner.level.event_manager

		if self.owner.level:
			self.subscribe()

		# Accumulate resists
		for dtype, resist in self.resists.items():
			self.owner.resists[dtype] += resist

		# Accumulate spell bonuses
		for attr, amt in self.global_bonuses.items():
			owner.global_bonuses[attr] += amt

		for attr, amt in self.global_bonuses_pct.items():
			owner.global_bonuses_pct[attr] += amt

		for spell_class, bonuses in self.spell_bonuses.items():
			for attr, amt in bonuses.items():
				owner.spell_bonuses[spell_class][attr] += amt

		for spell_class, bonuses in self.spell_bonuses_pct.items():
			for attr, amt in bonuses.items():
				owner.spell_bonuses_pct[spell_class][attr] += amt

		for tag, bonuses in self.tag_bonuses.items():
			for attr, amt in bonuses.items():
				owner.tag_bonuses[tag][attr] += amt

		for tag, bonuses in self.tag_bonuses_pct.items():
			for attr, amt in bonuses.items():
				owner.tag_bonuses_pct[tag][attr] += amt

		# Modify spells
		for spell in self.owner.spells:
			self.modify_spell(spell)

		# Add all new spells from this buff
		if self.spells:
			for spell in self.spells:
				if spell.name not in [s.name for s in self.owner.spells]:
					spell.added_by_buff = True
					self.owner.add_spell(spell)

		# Modify sprite on transforms
		if self.transform_asset:
			assert(self.stack_type == STACK_TYPE_TRANSFORM)
			self.owner.transform_asset = self.transform_asset

		# Update spells whos max charges have changed
		for spell in self.owner.spells:
			if spell not in prev_max_charges:
				continue

			charge_diff = spell.get_stat('max_charges') - prev_max_charges[spell]
			spell.cur_charges += charge_diff

	def unapply(self):

		assert(self.applied)
		self.applied = False

		prev_max_charges = {spell: spell.get_stat('max_charges') for spell in self.owner.spells}

		self.on_unapplied()

		# TODO- put passive effect stuff aka resistances here

		for dtype, resist in self.resists.items():
			self.owner.resists[dtype] -= resist

		# Unaccumulate spell bonuses
		for attr, amt in self.global_bonuses.items():
			self.owner.global_bonuses[attr] -= amt

		# Unaccumulate spell bonuses
		for attr, amt in self.global_bonuses_pct.items():
			self.owner.global_bonuses_pct[attr] -= amt

		for spell_class, bonuses in self.spell_bonuses.items():
			for attr, amt in bonuses.items():
				self.owner.spell_bonuses[spell_class][attr] -= amt

		for spell_class, bonuses in self.spell_bonuses_pct.items():
			for attr, amt in bonuses.items():
				self.owner.spell_bonuses_pct[spell_class][attr] -= amt

		for tag, bonuses in self.tag_bonuses.items():
			for attr, amt in bonuses.items():
				self.owner.tag_bonuses[tag][attr] -= amt

		for tag, bonuses in self.tag_bonuses_pct.items():
			for attr, amt in bonuses.items():
				self.owner.tag_bonuses_pct[tag][attr] -= amt


		# This is an intersting idea but it causes lots of race conditions when writing death triggers
		#self.owner = None

		spells_from_other_buffs = [s.name for b in self.owner.buffs for s in b.spells if b != self]
		for spell in self.owner.spells:

			# Remove all spells granted only by this buff
			if spell.added_by_buff and spell.name not in spells_from_other_buffs:
				self.owner.remove_spell(spell)

			self.unmodify_spell(spell)

		# Modify sprite on transforms
		if self.transform_asset:
			assert(self.stack_type == STACK_TYPE_TRANSFORM)
			assert(self.transform_asset == self.owner.transform_asset)
			self.owner.transform_asset = None
			self.owner.Transform_Anim = None

		self.unsubscribe()

		# Update spells whos max charges have changed
		for spell in self.owner.spells:
			if spell not in prev_max_charges:
				continue

			charge_diff = spell.get_stat('max_charges') - prev_max_charges[spell]
			spell.cur_charges += charge_diff

	def on_add_spell(self, spell):
		self.modify_spell(spell)

	def on_remove_spell(self, spell):
		self.unmodify_spell(spell)

	def subscribe(self):
		event_manager = self.owner.level.event_manager

		for event_type, trigger in self.owner_triggers.items():
			event_manager.register_entity_trigger(event_type, self.owner, trigger)
		for event_type, trigger in self.global_triggers.items():
			event_manager.register_global_trigger(event_type, trigger)

	def unsubscribe(self):
		event_manager = self.owner.level.event_manager
		
		for event_type, trigger in self.owner_triggers.items():
			event_manager.unregister_entity_trigger(event_type, self.owner, trigger)
		for event_type, trigger in self.global_triggers.items():
			event_manager.unregister_global_trigger(event_type, trigger)


	def process_conversions(self, evt): 
		# Do not deal damage to dead units
		if not evt.unit.is_alive():
			return

		# Global conversions: whenever an enemy takes any damage of the given type, redeal it as another type
		if evt.damage_type in self.conversions and _Level.are_hostile(self.owner, evt.unit):
			for dest_dtype, mult in self.conversions[evt.damage_type].items():
				self.owner.level.queue_spell(self.deal_conversion_damage(evt, mult, dest_dtype))


		# Check for conversions of 1) the spell which dealt the damage and 2) the spell which summoned the creature that cast the spell (if applicable)
		sources = [evt.source]
		if evt.source.owner:
			if type(evt.source.owner.source) in self.spell_conversions:
				sources.append(evt.source.owner.source)

		for source in sources:
			# Spell conversions only convert damage from the owner's spells (or minions)
			if source.owner != self.owner:
				continue

			if type(source) in self.spell_conversions:
				if evt.damage_type in self.spell_conversions[type(source)]:
					for dest_dtype, mult in self.spell_conversions[type(source)][evt.damage_type].items():
						self.owner.level.queue_spell(self.deal_conversion_damage(evt, mult, dest_dtype))
				
	def deal_conversion_damage(self, evt, mult, dest_dtype):
		if not evt.unit.is_alive():
			return
		for i in range(6):
			yield
		damage = round(mult * evt.damage)
		if damage > 0:
			evt.unit.deal_damage(damage, dest_dtype, self)
		
		# Todo- change up timings?

	# Called on each spell the owner has once
	def modify_spell(self, spell):
		pass

	def unmodify_spell(self, spell):
		pass

	# For examine
	def get_tooltip(self):
		return self.description

	def get_tooltip_color(self):
		return self.color if self.color else Color(255, 255, 255)

	def get_extra_examine_tooltips(self):
		return []

	def summon(self, unit, target=None, radius=5, team=None, sort_dist=True):
		unit.source = self
		if not target:
			target = Point(self.owner.x, self.owner.y)
		return self.owner.level.summon(self.owner, unit, target, radius, team, sort_dist)



ABORT_CHANNEL = 99
class ChannelBuff(Buff):

	def __init__(self, spell, target, cast_after_channel=False, channel_check=None, on_stop=None):
		Buff.__init__(self)
		self.spell = spell
		self.name = "Channeling"
		self.spell_target = target
		self.turns = 0
		self.passed = True
		self.owner_triggers[_Event.EventOnPass] = self.on_pass
		self.stack_type = STACK_INTENSITY

		self.buff_type = BUFF_TYPE_BLESS

		self.cast_after_channel = cast_after_channel
		self.channel_check = channel_check

		self.on_stop=on_stop

	def on_applied(self, owner):
		self.channel_turns = 0
		self.max_channel = self.turns_left

		buffs = [b for b in owner.buffs if isinstance(b, ChannelBuff)]
		for b in buffs:
			if b.spell != self.spell:
				owner.remove_buff(b)

	def on_unapplied(self):
		if self.on_stop:
			self.on_stop()
		
	def on_advance(self):

		self.channel_turns += 1

		if not self.passed:
			self.owner.remove_buff(self)
			return

		cast = False
		if not self.cast_after_channel:
			cast = True
			self.owner.level.queue_spell(self.spell(self.spell_target.x, self.spell_target.y, channel_cast=True))

		if self.cast_after_channel and self.channel_turns == self.max_channel:
			cast = True
			self.owner.level.queue_spell(self.spell(self.spell_target.x, self.spell_target.y, channel_cast=True))

		if cast and self.owner.is_player_controlled:
			self.owner.level.show_effect(0, 0, _Level.Tags.Sound_Effect, 'sorcery_ally')

		self.passed = False

	def on_pass(self, evt):
		self.passed = True

# SpellUpgrade class moved to Upgrade.py

class Immobilize(Buff):

	def on_init(self):
		self.buff_type = BUFF_TYPE_CURSE
		self.stack_type = STACK_NONE
		self.name = "Immobilized"

class SiegeWeaponBuff(Buff):

	def __init__(self, operator_name):
		self.operator_name = operator_name
		Buff.__init__(self)

	def on_attempt_advance(self):
		return False

	def on_init(self):
		self.name = "Siege Machine"
		self.buff_type = BUFF_TYPE_PASSIVE
		self.description = "Must be operated by an adjacent %s." % self.operator_name

class BlindBuff(Buff):

	def on_init(self):
		self.name = "Blind"
		self.stack_type	= STACK_REPLACE
		self.buff_type = BUFF_TYPE_CURSE
		self.asset = ['status', 'blind']
		self.description = "All spells reduced to melee range"


class BerserkBuff(Buff):

	def __init__(self):
		Buff.__init__(self)
		self.name = "Berserk"
		self.buff_type = BUFF_TYPE_CURSE
		self.stack_type	= STACK_NONE
		self.asset = ['status', 'berserk']
		self.color = Color(255, 0, 0)

class Stun(Buff):

	def on_init(self):
		self.buff_type = BUFF_TYPE_CURSE
		self.stack_type	= STACK_NONE
		self.name = "Stunned"
		self.color = Color(220, 220, 220)
		self.asset = ['status', 'stun']
		self.description = "Cannot move or cast spells."
		self.freeze_animation = True

	def on_attempt_advance(self):
		return False

	def on_attempt_apply(self, owner):
		if owner.gets_clarity and owner.has_buff(Stun):
			return False
		return True

	def on_unapplied(self):
		if self.owner.gets_clarity:
			self.owner.apply_buff(StunImmune(), 1)

	def on_applied(self, owner):
		if owner.has_buff(StunImmune):
			return ABORT_BUFF_APPLY

class Silence(Buff):

	def on_init(self):
		self.buff_type = BUFF_TYPE_CURSE
		self.stack_type = STACK_NONE
		self.name = "Silenced"
		self.asset = ['status', 'silence']
		self.description = "Cannot cast spells"

	def on_unapplied(self):
		if self.owner.gets_clarity:
			self.owner.apply_buff(StunImmune(), 1)

	def on_applied(self, owner):
		if owner.has_buff(StunImmune):
			return ABORT_BUFF_APPLY

# Its stun but you do a coward move each turn
class FearBuff(Stun):

	def __init__(self):
		Stun.__init__(self)
		self.name = "Fear"
		self.color = _Level.Tags.Dark.color
		self.asset = ['status', 'fear']
		self.freeze_animation = False

	def on_advance(self):

		# Dont move if you are also stunned frozen slept ect
		other_stuns = [b for b in self.owner.buffs if isinstance(b, Stun) and b != self]
		if other_stuns:
			return

		# Flee one square
		p = self.owner.get_flee_target()
		if p is not None and not self.owner.stationary:
			self.owner.level.act_move(self.owner, p.x, p.y, force_swap=True)


class StunImmune(Buff):

	def on_init(self):
		self.buff_type = BUFF_TYPE_BLESS
		self.stack_type = STACK_NONE
		self.name = "Clarity"

	def get_tooltip(self):
		return "Cannot be stunned, frozen, or petrified."

class CowardBuff(Buff):

	def on_init(self):
		self.name = "Running Away"

	def on_applied(self, owner):
		self.owner.is_coward = True

	def on_unapplied(self):
		self.owner.is_coward = False


