from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class BloodflameSpell(Spell):

	def on_init(self):
		self.name = "Bloodflame"
		self.tags = [Tags.Blood, Tags.Fire, Tags.Enchantment]
		self.duration = 5
		self.hp_cost = 30
		self.max_charges = 1
		self.level = 5
		self.quick_cast = True
		self.range = 0


	def get_description(self):
		return ("For [{duration}_turns:duration] your [fire] spells gain quickcast.\n")

	def cast_instant(self, x, y):
		self.owner.apply_buff(BloodflameBuff(), 1)
		self.owner.level.show_effect(self.owner.x, self.owner.y, Tags.Blood)

from .BloodflameBuff import BloodflameBuff

