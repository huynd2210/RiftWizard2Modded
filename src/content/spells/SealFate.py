from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class SealFate(Spell):

	def on_init(self):
		self.name = "Seal Fate"
		self.range = 8
		self.max_charges = 13
		self.tags = [Tags.Enchantment, Tags.Dark]
		self.level = 3
		self.delay = 4

		self.stats.append('delay')

		self.damage = 160
		self.upgrades['requires_los'] = (-1, 2, "Blindcasting", "Seal Fate can be cast without line of sight")
		self.upgrades['spreads'] = (1, 2, "Spreading Curse", "When Sealed Fate's duration expires, it jumps to a random enemy in line of sight.")
		self.upgrades['genocide'] = (1, 8, "Genocide", "Seal Fate effects all enemies with the same name as target.")

		self.can_target_empty = False

	def cast_instant(self, x, y):
		unit = self.caster.level.get_unit_at(x, y)
		if not unit:
			return

		if self.get_stat('genocide'):
			units = [u for u in self.caster.level.units if u.name == self.caster.level.get_unit_at(x, y).name]
		else:
			units = [unit]

		for unit in units:
			unit.apply_buff(SealedFateBuff(self), self.get_stat('delay'))

	def get_description(self):
		return "After [{delay}_turns:duration], deal [{damage}_dark:dark] damage to target unit.".format(**self.fmt_dict())

from .SealedFateBuff import SealedFateBuff

