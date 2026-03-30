from Level import *

from CommonContent import *

import random


class Hibernate(Spell):

	def on_init(self):
		self.name = "Hibernate"
		self.description = "Freezes self for 4 turns"
		self.duration = 4
		self.healing = 20

		self.cool_down = 9
		self.range = 0

	def can_cast(self, x, y):
		return self.caster.cur_hp <= self.caster.max_hp - 15 and Spell.can_cast(self, x, y)

	def cast_instant(self, x, y):
		self.caster.apply_buff(FrozenBuff(), self.get_stat('duration'))
