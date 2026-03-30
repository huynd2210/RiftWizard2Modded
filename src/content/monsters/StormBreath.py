from Level import *

from CommonContent import *

import random


from .BreathWeapon import BreathWeapon

class StormBreath(BreathWeapon):

	def on_init(self):
		self.name = "Storm Breath"
		self.damage = 10
		self.damage_type = Tags.Lightning

	def get_description(self):
		return "Breathes a cone of storm clouds, dealing %d damage" % self.damage

	def per_square_effect(self, x, y):
		cloud = StormCloud(self.caster, self.get_stat('damage'))
		cloud.source = self
		self.caster.level.add_obj(cloud, x, y)


from .Breath import Breath
