from Level import *

from CommonContent import *

import random


class FiendStormBolt(Spell):

	def on_init(self):
		self.name = "Storm Bolt"
		self.description = "A beam which leaves storm clouds along its path"
		self.damage = 9
		self.damage_type = Tags.Lightning
		self.cool_down = 2
		self.range = 7

	def cast_instant(self, x, y):
		for p in self.caster.level.get_points_in_line(self.caster, Point(x, y), find_clear=True)[1:]:
			self.caster.level.deal_damage(p.x, p.y, self.damage, self.damage_type, self)
			self.caster.level.add_obj(StormCloud(self.caster, self.damage), p.x, p.y)
