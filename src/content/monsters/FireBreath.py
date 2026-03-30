from Level import *

from CommonContent import *

import random


from .BreathWeapon import BreathWeapon

class FireBreath(BreathWeapon):

	def on_init(self):
		self.name = "Fire Breath"
		self.damage = 9
		self.damage_type = Tags.Fire

	def get_description(self):
		return "Breathes a cone of %s dealing %d damage" % (self.damage_type.name.lower(), self.damage)

	def per_square_effect(self, x, y):
		self.caster.level.deal_damage(x, y, self.damage, self.damage_type, self)


from .Breath import Breath
