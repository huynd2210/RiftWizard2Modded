from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class InfernoCloud(Cloud):

	def __init__(self, owner, damage):
		Cloud.__init__(self)
		self.damage = damage
		self.owner = owner
		self.color = Color(180, 0, 0)
		self.spread_chance = .7
		self.duration = 5
		self.name = "Inferno"
		self.description = "A spreading cloud of fire.  Deals %d damage to creatures caught within each turn."

	def on_advance(self):

		# Deal damage to units in the fire
		if self.level.get_unit_at(self.x, self.y):
			self.owner.level.deal_damage(self.x, self.y, self.get_stat('damage'), Tags.Fire, self)

		if random.random() < self.spread_chance:	
			expansion_points = self.owner.level.get_adjacent_points(Point(self.x, self.y))

			expansion_points = [p for p in expansion_points if self.owner.level.can_walk(p.x, p.y)]

			point = random.choice(expansion_points)
			if not self.level.tiles[point.x][point.y].cloud:
				self.owner.level.add_obj(InfernoCloud(self.owner, self.get_stat('damage')), point.x, point.y)


