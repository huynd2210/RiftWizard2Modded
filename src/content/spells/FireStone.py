from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class FireStone(Prop):

	def __init__(self):
		self.name = "Fire Stone"
		self.asset = ['tiles', 'firestone']
		self.damage = 0
		self.radius = 0

	def on_unit_enter(self, player):
		candidates = self.level.get_units_in_los(self)
		candidates = [u for u in candidates if are_hostile(player, u)]
		candidates = sorted(candidates, key=lambda u: -distance(u, player))
		if candidates:
			target = candidates[0]
		else:
			target = player
		self.level.queue_spell(self.explode())
		self.level.remove_obj(self)

	def explode(self):
		for stage in Burst(self.level, self, self.radius):
			for point in stage:
				unit = self.level.get_unit_at(point.x, point.y)
				if unit and unit.team == TEAM_PLAYER:
					continue
				self.level.deal_damage(point.x, point.y, self.damage, Tags.Fire, self)

			for i in range(3):
				yield


