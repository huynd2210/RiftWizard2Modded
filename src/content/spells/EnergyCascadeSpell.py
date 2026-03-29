from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class EnergyCascadeSpell(Spell):

	def on_init(self):
		self.name = "Ion Tentacles"
		self.level = 8
		self.tags = [Tags.Lightning, Tags.Arcane, Tags.Enchantment]

		self.num_targets = 1
		self.damage = 7
		self.duration = 14
		self.range = 0
		self.max_charges = 1

		# TODO- upgrades
		# minion spawning somehow
		# poison?
		# stuns?

	def get_description(self):
		# TODO- real desc
		return ("Deals either [{damage}_arcane:arcane] or [{damage}_lightning:lightning] damage the nearest [{num_targets}:num_targets] enemies each turn.\n"
			    "Number of targets increases by 1 each turn for the first half of the duration, and decreases by 1 each turn for the second half.\n"
			    "Lasts [{duration}_turns:duration].").format(**self.fmt_dict())

	def cast_instant(self, x, y):
		self.caster.apply_buff(EnergyCascadeBuff(self), self.get_stat('duration'))

from .EnergyCascadeBuff import EnergyCascadeBuff

