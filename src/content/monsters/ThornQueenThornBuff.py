from Level import *

from CommonContent import *

import random




class ThornQueenThornBuff(Buff):

	def on_init(self):
		self.radius = 6

	def get_tooltip(self):
		return "Summons a fae thorn up to %d tiles away each turn." % self.radius

	def is_target_valid(self, t):
		return self.owner.level.tiles[t.x][t.y].can_walk and self.owner.level.tiles[t.x][t.y].unit is None

	def on_advance(self):
		valid_summon_points = [t for t in self.owner.level.get_points_in_ball(self.owner.x, self.owner.y, self.radius) if self.is_target_valid(t)]
		if valid_summon_points:
			p = random.choice(valid_summon_points)
			thorn = FaeThorn()
			thorn.team = self.owner.team
			self.owner.level.add_obj(thorn, p.x, p.y)


from .FaeThorn import FaeThorn
