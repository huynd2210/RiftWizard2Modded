from Level import *

from CommonContent import *

import random


class Approach(Spell):

	def __init__(self, target_name):
		self.target_name = target_name
		Spell.__init__(self)

	def on_init(self):
		# By default, only approach things up to 8 tiles away
		self.range = 8
		# By default, only approach things in los
		self.requires_los = False
		self.name = "Wander"
		self.description = "Walk towards a nearby %s" % self.target_name
		self.animate = False

	def can_cast(self, x, y):
		path = self.caster.level.find_path(self.caster, Point(x, y), self.caster, pythonize=True)
		if not path:
			return False
		if len(path) > self.range:
			return False
		return Spell.can_cast(self, x, y)

	def can_threaten(self, x, y):
		return False

	def get_ai_target(self):
		potentials = [u for u in self.caster.level.units if not are_hostile(u, self.caster) and u.name == self.target_name]

		# Filter LOS, range
		potentials = [u for u in potentials if self.can_cast(u.x, u.y)]

		if not potentials:
			return None

		# Always return closest to prevent thrashing
		potentials.sort(key = lambda u: distance(u, self.caster))

		# choose a random adjacent point to the target
		target = potentials[0]
		return target


	def cast_instant(self, x, y):
		adj_points = self.caster.level.get_points_in_ball(x, y, 1, diag=True)
		target_point = random.choice(list(adj_points))
		path = self.caster.level.find_path(self.caster, target_point, self.caster, pythonize=True)
		if not path:
			return

		p = path[0]
		if self.caster.level.can_move(self.caster, p.x, p.y):
			self.caster.level.act_move(self.caster, p.x, p.y)
