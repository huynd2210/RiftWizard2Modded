from Level import *

from CommonContent import *

import random


class ButterflyLightning(Spell):

	def on_init(self):
		self.range = 6
		self.name = "Lightning"
		self.damage = 9
		self.damage_type = Tags.Lightning
		self.cool_down = 3

	def get_description(self):
		return "Deals damage to all points in a line"

	def cast_instant(self, x, y):

		for p in self.caster.level.get_points_in_line(self.caster, Point(x, y), find_clear=True):
			self.caster.level.deal_damage(p.x, p.y, self.damage, self.damage_type, self)
