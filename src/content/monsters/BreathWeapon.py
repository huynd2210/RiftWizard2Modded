from Level import *

from CommonContent import *

import random


class BreathWeapon(Spell):

	def __init__(self):
		Spell.__init__(self)
		self.range = 7
		self.cool_down = 3
		self.angle = math.pi / 6.0
		self.ignore_walls = False
 
	def aoe(self, x, y):
		target = Point(x, y)
		return Burst(self.caster.level, 
				     Point(self.caster.x, self.caster.y), 
				     self.get_stat('range'), 
				     burst_cone_params=BurstConeParams(target, self.angle), 
				     ignore_walls=self.ignore_walls)
		
	def cast(self, x, y):
		for stage in self.aoe(x, y):
			for point in stage:
				# Do not impact self
				if self.caster.level.tiles[point.x][point.y].unit == self.caster:
					continue
				self.per_square_effect(point.x, point.y)
			yield

	# Do not allow targeting of tiles that canot be hit
	# Otherwise the ai wil do weird things
	def can_cast(self, x, y):
		if Point(x, y) not in self.get_impacted_tiles(x, y):
			return False
		return Spell.can_cast(self, x, y)

	def get_impacted_tiles(self, x, y):
		return [p for stage in self.aoe(x, y) for p in stage]

	def per_square_effect(self, x, y):
		pass
