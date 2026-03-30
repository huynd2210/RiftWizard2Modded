from Level import *

from CommonContent import *

import random


from .BreathWeapon import BreathWeapon

class GreenGorgonBreath(BreathWeapon):

	def __init__(self):
		BreathWeapon.__init__(self)
		self.name = "Green Gorgon Breath"
		self.duration = 15
		self.damage_type = Tags.Poison
		self.cool_down = 10
		self.range = 5
		self.angle = math.pi / 6.0

	def get_description(self):
		return "Applies 15 turns of poison"

	def per_square_effect(self, x, y):
		unit = self.caster.level.get_unit_at(x, y)
		if unit:
			self.caster.level.deal_damage(x, y, 0, self.damage_type, self)
			unit.apply_buff(Poison(), self.get_stat('duration'))
		else:
			self.caster.level.deal_damage(x, y, 0, self.damage_type, self)


from .Breath import Breath
