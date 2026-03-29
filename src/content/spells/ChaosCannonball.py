from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class ChaosCannonball(Spell):

	def on_init(self):
		self.name = "Chaos Cannonball"
		self.tags = [Tags.Chaos]
		self.dtypes = [Tags.Fire, Tags.Lightning, Tags.Physical]
		self.retarget = True
		self.radius = 1

	def can_cast(self, x, y):
		return self.caster.cur_hp >= self.caster.max_hp and Spell.can_cast(self, x, y)

	def cast(self, x, y):

		self.caster.cur_hp -= self.caster.max_hp // 2

		for dtype in self.dtypes:
			possible_targets = self.caster.level.get_units_in_ball(self.caster, self.range)
			possible_targets = [u for u in possible_targets if self.caster.level.can_see(u.x, u.y, self.caster.x, self.caster.y)]
			possible_targets = [u for u in possible_targets if are_hostile(self.caster, u)]
			if possible_targets:
				target = random.choice(possible_targets)
				x = target.x
				y = target.y

			for point in self.caster.level.get_points_in_line(self.caster, Point(x, y)):
				self.caster.level.deal_damage(point.x, point.y, 0, dtype, self)

			for stage in Burst(self.caster.level, Point(x, y), self.get_stat('radius')):
				for point in stage:
					self.caster.level.deal_damage(point.x, point.y, self.get_stat('damage'), dtype, self)

			yield
		yield

	def get_description(self):
		return ("Shoots a Fire, Lightning, and Physical Cannonball.\n") #Placeholder description, let me know what you want to put here


