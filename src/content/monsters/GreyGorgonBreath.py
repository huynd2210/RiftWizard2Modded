from Level import *

from CommonContent import *

import random


from .BreathWeapon import BreathWeapon

class GreyGorgonBreath(BreathWeapon):

	def __init__(self):
		BreathWeapon.__init__(self)
		self.name = "Grey Gorgon Breath"
		self.damage = 9
		self.damage_type = Tags.Physical
		self.cool_down = 10
		self.range = 5
		self.angle = math.pi / 6.0
		self.duration = 2

	def get_description(self):
		return "Applies petrify for 2 turns"

	def per_square_effect(self, x, y):
		self.caster.level.show_effect(x, y, Tags.Petrification)
		unit = self.caster.level.get_unit_at(x, y)
		if unit:
			self.caster.level.deal_damage(x, y, self.damage, self.damage_type, self)
			unit.apply_buff(PetrifyBuff(), self.get_stat('duration'))


from .Breath import Breath
