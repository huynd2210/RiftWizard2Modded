from Level import *

from CommonContent import *

import random


class Regrow(Spell):

	def on_init(self):
		self.name = "Regrow"
		self.description = "Heals self for 12 HP"
		self.cool_down = 3
		self.range = 0

	def can_cast(self, x, y):
		return self.caster.cur_hp < self.caster.max_hp

	def cast_instant(self, x, y):
		self.caster.deal_damage(-12, Tags.Heal, self)
