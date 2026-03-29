from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class Permenance(Spell):

	def on_init(self):
		self.max_charges = 4
		self.duration = 20
		self.name = "Permanence"
		self.tags = [Tags.Enchantment]
		self.level = 4
		self.range = 0
		self.upgrades['duration'] = (20, 3)

	def cast_instant(self, x, y):
		self.caster.apply_buff(PermenanceBuff(), self.get_stat('duration'))

	def get_description(self):
		return ("Your spells and temporary summons last an extra [5_turns:duration].\n"
				"This effect lasts [{duration}_turns:duration].").format(**self.fmt_dict())

from .PermenanceBuff import PermenanceBuff

