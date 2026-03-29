from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class DisintegrationCascadeSpell(Spell):

	def on_init(self):
		self.name = "Disintegration Cascade"
		self.tags = [Tags.Dark, Tags.Arcane, Tags.Enchantment]
		self.duration = 30
		self.max_charges = 3
		self.level = 5
		self.range = 0

	def get_description(self):
		return "For [{duration}_turns:duration], whenever 30 [dark] or [arcane] damage is dealt to an enemy, all enemies take 1 [physical] damage.".format(**self.fmt_dict())

	def cast_instant(self, x, y):
		self.caster.apply_buff(DisintegrationCascadeBuff(self), self.get_stat('duration'))		

from .DisintegrationCascadeBuff import DisintegrationCascadeBuff

