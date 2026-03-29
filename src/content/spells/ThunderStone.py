from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class ThunderStone(Prop):

	def __init__(self):
		self.name = "Thunder Stone"
		self.asset = ['tiles', 'thunderstone']
		self.damage = 0

	def on_unit_enter(self, player):
		candidates = self.level.get_units_in_los(self)
		candidates = [u for u in candidates if are_hostile(player, u)]
		candidates = sorted(candidates, key=lambda u: -distance(u, player))
		if candidates:
			target = candidates[0]
		else:
			target = player
		self.level.queue_spell(self.arc(target))
		self.level.remove_obj(self)

	def arc(self, target):

		self.level.deal_damage(self.x, self.y, 0, Tags.Lightning), self	
		for p in self.level.get_points_in_line(self, target)[1:]:
			unit = self.level.get_unit_at(point.x, point.y)
			if unit and unit.team == TEAM_PLAYER:
				continuenue
			self.level.deal_damage(p.x, p.y, self.damage, Tags.Lightning, self)
		yield


