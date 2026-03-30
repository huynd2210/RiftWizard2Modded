from Level import *

from CommonContent import *

import random


from .BreathWeapon import BreathWeapon

class CoatlBreath(BreathWeapon):

	def __init__(self):
		BreathWeapon.__init__(self)
		self.name = "Emerald Breath"
		self.duration = 15
		self.damage = 3
		self.damage_type = Tags.Poison
		self.cool_down = 6
		self.range = 7
		self.angle = math.pi / 6.0

	def get_description(self):
		return "Breath weapon, poisons enemies and shields allies"

	def per_square_effect(self, x, y):
		unit = self.caster.level.get_unit_at(x, y)
		if unit and are_hostile(self.caster, unit):
			self.caster.level.deal_damage(x, y, self.get_stat('damage'), self.damage_type, self)
			unit.apply_buff(Poison(), self.get_stat('duration'))
		elif unit and not are_hostile(self.caster, unit):
			unit.add_shields(1)
		else:
			self.caster.level.deal_damage(x, y, 0, self.damage_type, self)


from .Breath import Breath
