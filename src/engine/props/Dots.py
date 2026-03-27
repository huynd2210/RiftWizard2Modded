from collections import namedtuple
from Color import Color
from Item import Sprite
from .Prop import Prop
from Level import EventOnItemPickup, COLOR_MANA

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
