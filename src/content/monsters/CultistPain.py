from Level import *

from CommonContent import *

import random


class CultistPain(Spell):

	def on_init(self):
		self.name = "Pain"
		self.description = "Deals 1 damage to caster\nIgnores walls"
		self.requires_los = False
		self.range = 6
		self.damage = 1
		self.damage_type = Tags.Dark

	def cast_instant(self, x, y):
		self.caster.deal_damage(1, Tags.Physical, self)
		for p in self.caster.level.get_points_in_line(self.caster, Point(x, y))[1:-1]:
			self.caster.level.show_effect(p.x, p.y, Tags.Dark)
		self.caster.level.deal_damage(x, y, self.get_stat('damage'), Tags.Dark, self)
