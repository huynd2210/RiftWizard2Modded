from Level import *

from CommonContent import *

import random


from .BreathWeapon import BreathWeapon

class DarkBreath(BreathWeapon):

	def on_init(self):
		self.name = "Dark Breath"
		self.description = "Breathes a cone of dark energy, dealing dark damage and reanimating slain units as skeletons."
		self.damage = 11
		self.damage_type = Tags.Dark

	def per_square_effect(self, x, y):
		unit = self.caster.level.get_unit_at(x, y)
		damage = self.get_stat('damage')
		
		self.caster.level.deal_damage(x, y, damage, self.damage_type, self)

		if unit and not unit.is_alive():
			raise_skeleton(self.caster, unit)


from .Breath import Breath
