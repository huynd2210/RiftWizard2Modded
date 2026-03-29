from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class InfernoSpell(Spell):

	def on_init(self):
		self.range = 3
		self.max_charges = 1
		self.name = "Inferno"
		self.tags = [Tags.Fire]
		self.damage = 10

		self.level = 5

		self.requires_los = False
		self.range = 7

		self.upgrades['range'] = (5, 1)
		self.upgrades['max_charges'] = (2, 1)

	def get_description(self):
		return "Create a spreading inferno that deals damage each turn to units inside."

	def cast(self, x, y):
		self.caster.level.add_obj(InfernoCloud(self.caster, self.get_stat('damage')), x, y)
		yield

from .InfernoCloud import InfernoCloud

