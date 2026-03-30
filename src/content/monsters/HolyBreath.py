from Level import *

from CommonContent import *

import random


from .BreathWeapon import BreathWeapon

class HolyBreath(BreathWeapon):

	def on_init(self):
		self.name = "Holy Breath"
		self.description = "Breathes a cone of holy flame, dealing holy damage to enemies and healing allies"
		self.damage = 9
		self.damage_type = Tags.Holy

	def per_square_effect(self, x, y):
		unit = self.caster.level.get_unit_at(x, y)
		if unit and not are_hostile(self.caster, unit):
			self.caster.level.deal_damage(x, y, -self.damage, Tags.Heal, self)
		else:
			self.caster.level.deal_damage(x, y, self.damage, self.damage_type, self)


from .Breath import Breath
