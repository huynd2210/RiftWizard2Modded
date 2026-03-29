from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class BeautyIdolBuff(Buff):

	def __init__(self, spell):
		self.spell = spell
		Buff.__init__(self)

	def on_init(self):
		self.buff_type = BUFF_TYPE_PASSIVE

	def on_applied(self, owner):
		self.name = "Beauty"

	def on_advance(self):
		units = self.owner.level.get_units_in_los(self.owner)
		for u in units:
			if u == self.owner:
				continue
			
			if are_hostile(u, self.owner):
				u.deal_damage(1, Tags.Holy, self)
				if Tags.Undead in u.tags or Tags.Demon in u.tags:
					u.deal_damage(1, Tags.Lightning, self)

			else:
				u.deal_damage(-self.spell.get_stat('heal'), Tags.Heal, self)

	def get_tooltip(self):
		return "Deals 1 [holy] damage to all enemies in line of sight.  Deals an additional 1 [lightning] damage to [undead] and [demon] units.  Allies in line of sight are healed for 1 hp."


