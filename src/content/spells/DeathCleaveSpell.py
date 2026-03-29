from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class DeathCleaveSpell(Spell):

	def on_init(self):
		self.name = "Death Cleave"
		self.duration = 2
		self.upgrades['duration'] = (3, 3)
		self.upgrades['max_charges'] = (4, 2)
		#self.upgrades['cascade_range'] = (3, 4)
		self.max_charges = 4
		self.cascade_range = 5
		self.range = 0
		self.level = 4
		self.tags = [Tags.Enchantment, Tags.Arcane, Tags.Dark]

	def cast_instant(self, x, y):
		self.caster.apply_buff(DeathCleaveBuff(self), self.get_stat('duration') + 1) # +1 so as to not count the current turn

	def get_description(self):
		return ("Whenever a spell you cast kills its primary target, that spell is recast on a random valid enemy target.\n"
		  		"Lasts [{duration}_turns:duration].").format(**self.fmt_dict())

from .DeathCleaveBuff import DeathCleaveBuff

