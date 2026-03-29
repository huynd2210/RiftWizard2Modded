from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class PuritySpell(Spell):

	def on_init(self):
		self.name = "Purity"

		self.duration = 6
		self.level = 4
		self.max_charges = 4

		self.upgrades['duration'] = (6, 3)
		self.upgrades['max_charges'] = (4, 3)
		self.range = 0

		self.tags = [Tags.Holy, Tags.Enchantment]

	def get_description(self):
		return ("Lose all debuffs.\n"
				"You cannot gain new debuffs.\n"
				"Lasts [{duration}_turns:duration].").format(**self.fmt_dict())

	def cast_instant(self, x, y):
		buffs = list(self.caster.buffs)
		for b in buffs:
			if b.buff_type == BUFF_TYPE_CURSE:
				self.caster.remove_buff(b)
		self.caster.apply_buff(PurityBuff(), self.get_stat('duration'))

from .PurityBuff import PurityBuff

