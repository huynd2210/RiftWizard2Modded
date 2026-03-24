import random
from collections import namedtuple
import Level as _Level
from Level import Sprite, Color, LAST_LEVEL, TEAM_PLAYER, EventOnItemPickup, COLOR_MANA
from Level import Upgrade, Item, Equipment, Buff, Spell
from Level import tween_color, CHAR_SMALL_DOT

class Prop(object):

	def on_player_enter(self, player):
		pass

	def on_unit_enter(self, unit):
		pass

	def on_player_exit(self, player):
		pass

	def advance(self):
		pass

	def __reduce__(self):
		self.Sprite = None
		return object.__reduce__(self)

class Portal(Prop):
	def __init__(self, level_gen_params, reroll=False):
		self.sprite = Sprite(chr(25), Color(160, 160, 160))
		self.name = "Rift"
		self.level_gen_params = level_gen_params
		self.description = level_gen_params.get_description()
		self.next_level = None
		self.locked = True
		self.reroll = reroll

		self.asset = ['tiles', 'portal', 'dormant_portal']

	def on_player_enter(self, player):
		if self.reroll:
			self.next_level = None
			
		if not self.locked:
			self.level.cur_portal = self

	def advance(self):
		if self.level.gen_params.difficulty == LAST_LEVEL:
			self.level.show_effect(self.x, self.y, _Level.Tags.Arcane)
			self.level.remove_prop(self)

		if all(u.team == TEAM_PLAYER for u in self.level.units):
			self.unlock()

	def unlock(self):
		self.locked = False
		self.sprite.color = Color(255, 50, 255)

		self.asset = ['tiles', 'portal', 'active_portal']

	
EventOnHealDotConsumed = namedtuple("EventOnHealDotConsumed", "consumer")
class HealDot(Prop):

	def __init__(self):
		self.sprite = Sprite(chr(7), color=Color(255, 100, 100))
		self.name = "Heal Dot"
		self.description = "Restores max health"

	def on_player_enter(self, player):

		self.level.event_manager.raise_event(EventOnHealDotConsumed(player), player)
		player.cur_hp += player.max_hp
		player.cur_hp = min(player.cur_hp, player.max_hp)
		self.level.remove_prop(self)

class ManaDot(Prop):
	def __init__(self):
		self.name = "Memory Orb"
		self.sprite = Sprite(chr(249), color=COLOR_MANA)
		self.description = "Grants 1 SP"
		self.asset = ['tiles', 'items', 'animated', 'mana_orb']

	def on_player_enter(self, player):
		player.xp = player.xp + 1
		self.level.remove_prop(self)
		self.level.event_manager.raise_event(EventOnItemPickup(self), player)


class ChargeDot(Prop):
	def __init__(self):
		self.name = "Spell Recharge"
		self.sprite = Sprite(chr(7), color=COLOR_MANA)
		self.mana = 100
		self.description = "Restores all spell charges"

	def on_player_enter(self, player):
		for spell in player.spells:
			spell.cur_charges = spell.max_charges
		self.level.remove_prop(self)

class SpellScroll(Prop):

	def __init__(self, spell):
		self.spell = spell
		self.name = 'Scroll: %s' % spell.name
		self.description = 'Learn %s for free' % spell.name
		self.asset = ['tiles', 'library', 'library_white']

	def on_player_enter(self, player):
		if self.spell not in player.spells:
			player.add_spell(self.spell)
			self.level.remove_prop(self)
			self.level.event_manager.raise_event(EventOnItemPickup(self), player)

class HeartDot(Prop):
	def __init__(self, bonus=10):
		self.name = "Ruby Heart"
		self.bonus = bonus
		self.description = "Increase max hp by %d" % self.bonus
		self.sprite = Sprite(chr(3), Color(255, 0, 0))
		self.asset = ['tiles', 'items', 'animated', 'ruby_heart']

	def on_player_enter(self, player):
		player.max_hp += self.bonus
		player.cur_hp += self.bonus
		self.level.remove_prop(self)
		self.level.event_manager.raise_event(EventOnItemPickup(self), player)

class GoldDot(Prop):
	def __init__(self):
		self.name = "Gold"
		self.sprite = Sprite(chr(249), color=Color(252, 186, 3))
		self.gold = 1
		self.description = "%d gold seeking a worthy owner" % self.gold

	def on_player_enter(self, player):
		player.gold += self.gold
		self.level.remove_prop(self)

CURRENCY_GOLD = 0
CURRENCY_PICK = 2
CURRENCY_MAX_HP = 3

class PlaceOfPower(Prop):

	def __init__(self, tag=None):
		if not tag:
			tag = random.choice(_Level.Knowledges)
		self.tag = tag
		self.name = "%s Circle" % self.tag.name
		self.sprite = Sprite(chr(247), self.tag.color)
		self.description = '%s spells, spell upgrades, and passive skills are 1SP cheaper here' % self.tag.name
		self.asset = ['tiles', 'circleofpower', 'circleofpower']

	def on_player_enter(self, player):
		player.discount_tag = self.tag

	def on_player_exit(self, player):
		player.discount_tag = None

class NPC(Prop):

	def __init__(self, name, description, dialogue, color):
		self.name = name
		self.description = description
		self.dialogue = dialogue
		self.sprite = Sprite(chr(2), color)

	def on_player_enter(self, player):
		self.level.cur_chatter = self

	def advance(self):

		if random.random() < .75:
			return

		move_points = list(self.level.get_adjacent_points(Point(self.x, self.y)))
		random.shuffle(move_points)
		for p in move_points:
			if self.level.tiles[p.x][p.y].prop == None:
				self.level.remove_obj(self)
				self.level.add_obj(self, p.x, p.y)
				return

class Shop(Prop):

	def __init__(self):
		self.sprite = Sprite('$')
		self.items = []

		self.name = "Shop"
		self.description = "What wonders could be contained for sale within?"
		self.currency = CURRENCY_PICK

		# For now...
		self.asset = ['tiles', 'shrine', 'shrine_white']

	def buy(self, shopper, item):

		assert(isinstance(shopper, _Level.Unit))
		assert(item in self.items)

		self.on_buy(shopper, item)

		if isinstance(item, Item):
			shopper.add_item(item)
		elif isinstance(item, Equipment):
			shopper.equip(item)
		elif isinstance(item, Buff):
			shopper.apply_buff(item)
		elif isinstance(item, Spell):
			shopper.add_spell(item)
		else:
			assert(False)

		if self.currency == CURRENCY_PICK:
			self.level.cur_shop = None
			self.level.remove_prop(self)
			self.items = []
		elif self.currency == CURRENCY_MAX_HP:
			self.items.remove(item)
			shopper.max_hp -= item.cost
			if shopper.max_hp < shopper.cur_hp:
				shopper.cur_hp = shopper.max_hp
		else:
			self.items.remove(item)


	def on_buy(self, shopper, item):
		pass

	def can_shop(self, shopper, item):
		if item is None:
			return True
	
		if item not in self.items:
			return False

		assert(isinstance(shopper, _Level.Unit))

		if self.currency == CURRENCY_GOLD:
			return shopper.gold >= item.cost
		if self.currency == CURRENCY_PICK:
			return True
		if self.currency == CURRENCY_MAX_HP:
			return shopper.max_hp > item.cost

	def on_player_enter(self, player):
		player.level.cur_shop = self

class ShiftingShop(Shop):

	def __init__(self, get_items_func):
		self.get_items_func = get_items_func
		Shop.__init__(self)

	def on_player_enter(self, player):
		self.items = self.get_items_func()
		Shop.on_player_enter(self, player)

class ShrineShop(ShiftingShop):

	def on_buy(self, shopper, item):
		# remove any other shrine buffs on the same spell
		pre_existing = [b for b in shopper.buffs if isinstance(b, Upgrade) and b.prereq == item.prereq and b.shrine_name and b != item]
		for b in pre_existing:
			shopper.remove_buff(b)

		# TODO- summon guardian here?

class EquipPickup(Prop):

	def __init__(self, item):
		self.item = item
		self.description = item.description
		self.name = item.name
		self.asset = item.get_asset()

	def on_player_enter(self, player):
		self.level.remove_prop(self)
		self.level.event_manager.raise_event(EventOnItemPickup(self.item), player)

		# Todo- by default do not swap with held item
		player.equip(self.item)
		
class ItemPickup(Prop):

	def __init__(self, item):
		self.item = item
		self.name = item.name
		self.description = item.description
		self.cost = 1

		self.asset = item.get_asset()
		

	def on_player_enter(self, player):
		if len(player.items) >= 10 and self.item.name not in [i.name for i in player.items]:
			return
		
		existing = [i for i in player.items if i.name == self.name]
		if existing:
			if player.stack_max is not None and existing[0].quantity >= player.stack_max:
				return

		player.add_item(self.item)
		self.level.remove_prop(self)
		self.level.event_manager.raise_event(EventOnItemPickup(self.item), player)

class LiquidChasms(object):

	class LiquidTile(object):

		def __init__(self, tile, environment):
			self.environment = environment
			self.sprite = Sprite(247, self.environment.wave_color)

			tile.sprite_override = self.sprite

			self.sprite.bg_color = tween_color(self.environment.bg_min_color, self.environment.bg_max_color, random.random())
			self.pick_water_color()

		def advance(self):
			if random.random() < self.environment.shift_chance:
				self.pick_water_color()

		def pick_water_color(self):
			t = random.random()
			dest_color = tween_color(self.environment.bg_min_color, self.environment.bg_max_color, t)
			self.sprite.bg_color = tween_color(self.sprite.bg_color, dest_color, self.environment.shift_amount)

	# Liquid- put a wave tile in each chasm
	# Each frame, shift each tiles bg color by its color velocity
	# Each frame, chance to change  bg color velocity

	def __init__(self, level):

		self.wave_color = Color(0, 0, 64)

		self.bg_min_color = Color(0, 0, 80)
		self.bg_max_color = Color(0, 0, 150)

		self.shift_amount = .15

		self.shift_chance = .05
		self.tiles = None
		self.level = level

	def advance(self):
		if self.tiles is None:
			self.tiles = [self.LiquidTile(tile, self) for tile in self.level.iter_tiles() if tile.is_chasm]

		for tile in self.tiles:
			tile.advance()



class StarrySkyChasms(object):

	class Star(object):

		def __init__(self, tile, color, lifetime):
			self.tile = tile
			self.sprite = Sprite(CHAR_SMALL_DOT, Color(0, 0, 0) )
			self.lifetime = lifetime
			self.frame = 0
			self.finished = False
			self.tile.sprite_override = self.sprite

			self.color = color

		def advance(self):
			self.frame += 1
			glow = 1

			t = 1.0 - (abs(self.frame - (self.lifetime / 2)) / (self.lifetime / 2.0))
			t = t * t

			self.sprite.color = tween_color(Color(0, 0, 0), self.color, t)

			if self.frame >= self.lifetime:
				self.tile.sprite_override = None
				self.finished = True


	def __init__(self, level):
		self.level = level
		self.star_freq = .00125   # each frame's chance of idle chasms showing glimmering star
		self.stars = {}

		self.star_lifetime = 400
		self.star_lifetime_var = 200

		self.colors = [
			Color(100, 180, 255),
			Color(100, 100, 155),
			Color(50,  150, 255),
			Color(100, 255, 255),
			Color(100, 120, 250)
		]

		self.has_advanced = False


	def advance(self):
		if not self.has_advanced:
			self.has_advanced = True
			for i in range(120):
				self.advance()

		for tile in self.level.iter_tiles():
			
			if tile in self.stars and not tile.is_chasm:
				del(self.stars[tile])

			if tile in self.stars and tile.is_chasm:

				self.stars[tile].advance()
				if self.stars[tile].finished:
					del(self.stars[tile])

			if tile not in self.stars and tile.is_chasm:
				if random.random() < self.star_freq:
					self.stars[tile] = self.Star(tile, random.choice(self.colors), random.randint(self.star_lifetime, self.star_lifetime + self.star_lifetime_var))

