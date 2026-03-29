from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class DispersionFieldSpell(Spell):

	def on_init(self):
		self.name = "Dispersion Field"
		self.level = 4
		self.tags = [Tags.Enchantment, Tags.Arcane, Tags.Translocation]

		self.max_charges = 3
		self.duration = 7
		self.num_targets = 3

		self.range = 0
		self.radius = 6

		self.upgrades['num_targets'] = (2, 2)
		self.upgrades['duration'] = (5, 1)
		self.upgrades['max_charges'] = (5, 4)

	def get_description(self):
		return ("Each turn, teleport [{num_targets}_enemies:num_targets] in a [{radius}_tile:radius] radius to random locations on the map.\n"
				"Lasts [{duration}_turns:duration].").format(**self.fmt_dict())

	def cast_instant(self, x, y):
		self.caster.apply_buff(DispersionFieldBuff(self), self.get_stat('duration'))

from .DispersionFieldBuff import DispersionFieldBuff

