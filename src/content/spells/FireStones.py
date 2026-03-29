from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class FireStones(Spell):

	def on_init(self):
		self.name = "Fire Stones"
		self.description = "Create several firestones nearby on the ground.  When a unit step on a stone, it bursts into flames, dealing damage to enemies in an area."
		self.level = 2
		self.tags = [Tags.Fire, Tags.Sorcery]

		self.damage = 16
		self.num_stones = 4
		self.radius = 3
		self.max_charges = 12
		self.range = 0

		self.upgrades['damage'] = (11, 3)
		self.upgrades['num_stones'] = (2, 2)
		self.upgrades['radius'] = (2, 3)

	def cast_instant(self, x, y):

		candidate_points = self.caster.level.get_points_in_ball(x, y, 3)

		def can_target(p):
			tile = self.caster.level.tiles[p.x][p.y]
			if tile.prop:
				return False
			if not tile.can_walk:
				return False
			return True

		candidate_points = [p for p in candidate_points if can_target(p)]

		random.shuffle(candidate_points)

		for i in range(self.get_stat('num_stones')):
			if not candidate_points:
				break
			p = candidate_points.pop()
			prop = FireStone()
			prop.damage = self.get_stat('damage')
			prop.radius = self.get_stat('radius')
			self.caster.level.add_obj(prop, p.x, p.y)

from .FireStone import FireStone

