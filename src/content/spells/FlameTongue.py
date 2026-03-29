from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class FlameTongue(Spell):

	def on_init(self):
		self.name = "Flame Tongue"
		self.level = 1
		self.damage = 6
		self.max_charges = 28
		self.range = 5

		self.tags = [Tags.Fire, Tags.Sorcery]

		self.description = "Deal fire damage in a beam"

		self.upgrades['range'] = (3, 1)
		self.upgrades['damage'] = (5, 1)

	def get_impacted_tiles(self, x, y):
		for point in Bolt(self.caster.level, Point(self.caster.x, self.caster.y), Point(x, y)):
			yield point

	def cast(self, x, y):
		for point in self.get_impacted_tiles(x, y):
			self.caster.level.deal_damage(point.x, point.y, self.get_stat('damage'), Tags.Fire, self)

		yield


