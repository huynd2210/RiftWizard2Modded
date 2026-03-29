from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class WitchCoven(Spell):

	def on_init(self):
		self.name = "Witch Coven"
		self.tags = [Tags.Dark, Tags.Conjuration]
		self.level = 4
		self.max_charges = 1
		self.range = 3

	def can_cast(self, x, y):
		if self.owner.level.tiles[x][y].prop:
			return False
		return Spell.can_cast(self, x, y)

	def cast(self, x, y):
		prop = PlaceOfPower(Tags.Dark)
		self.owner.level.show_effect(x, y, Tags.Dark)
		self.owner.level.add_obj(prop, x, y)
		yield

		adj = list(self.owner.level.get_adjacent_points(Point(x, y)))
		random.shuffle(adj)
		for p in adj:
			witch = Witch()
			apply_minion_bonuses(self, witch)
			self.summon(witch, target=p)
			yield

	def get_impacted_tiles(self, x, y):
		adj = list(self.owner.level.get_adjacent_points(Point(x, y)))
		return [Point(x, y)] + adj

	def get_description(self):
		return ("Summons a Dark Circle surrounded by Witches.")


