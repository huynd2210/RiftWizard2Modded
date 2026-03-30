from Level import *

from CommonContent import *

import random


class MonsterVoidBeam(Spell):

	def on_init(self):
		self.requires_los = False
		self.range = 6
		self.name = "Void Beam"
		self.damage = 7
		self.damage_type = Tags.Arcane
		self.cool_down = 3

	def get_description(self):
		return "Deals damage and destroys walls in a line"

	def cast_instant(self, x, y):
		for p in self.caster.level.get_points_in_line(self.caster, Point(x, y))[1:]:
			self.caster.level.deal_damage(p.x, p.y, self.damage, Tags.Arcane, self)
			
			if not self.caster.level.tiles[p.x][p.y].can_see:
				self.caster.level.make_floor(p.x, p.y)
