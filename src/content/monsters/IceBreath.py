from Level import *

from CommonContent import *

import random


from .BreathWeapon import BreathWeapon

class IceBreath(BreathWeapon):

	def on_init(self):
		self.name = "Ice Breath"
		self.damage = 7
		self.damage_type = Tags.Ice
		self.duration = 2

	def get_description(self):
		return "Breathes a cone of ice dealing %d damage and freezing units for 2 turns" % self.damage

	def per_square_effect(self, x, y):
		self.caster.level.deal_damage(x, y, self.damage, self.damage_type, self)
		unit = self.caster.level.get_unit_at(x, y)
		if unit:
			unit.apply_buff(FrozenBuff(), self.get_stat('duration'))


from .Breath import Breath
