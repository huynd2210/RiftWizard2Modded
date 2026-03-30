from Level import *

from CommonContent import *

import random




class ThornQueenFairySummonSpell(Spell):

	def on_init(self):
		self.range = 0
		self.name = "Fae Queen's Guard"
		self.cool_down = 10
		self.description = "Summons 4 Evil Faeries for 15 turns"

	def get_ai_target(self):
		return Point(self.caster.x, self.caster.y)

	def cast_instant(self, x, y):
		for i in range(4):
			unit = EvilFairy()
			unit.turns_to_death = 15
			unit.team = self.caster.team
			point = self.caster.level.get_summon_point(self.caster.x, self.caster.y)
			if point:
				self.caster.level.add_obj(unit, point.x, point.y)


from .EvilFairy import EvilFairy
