from Level import *

from CommonContent import *

import random


class BlizzardBeastBuff(Buff):

	def on_init(self):
		self.name = "Ice Spores"
		self.radius = 2
		self.owner_triggers[EventOnDamaged] = self.on_damaged
		self.description = "When damaged, creates 2 blizzards up to %d tiles away" % self.radius

	def on_damaged(self, evt):
		for _ in range(2):
			points = self.owner.level.get_points_in_ball(self.owner.x, self.owner.y, self.radius)
			points = [p for p in points if not self.owner.level.tiles[p.x][p.y].cloud and self.owner.level.tiles[p.x][p.y].can_see]
			if points:
				p = random.choice(points)
				cloud = BlizzardCloud(self.owner)
				self.owner.level.add_obj(cloud, p.x, p.y)
