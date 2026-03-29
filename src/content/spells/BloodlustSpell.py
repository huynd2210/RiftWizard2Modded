from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class BloodlustSpell(Spell):

	def on_init(self):
		self.name = "Boiling Blood"
		self.max_charges = 11
		self.duration = 7
		self.extra_damage = 6
		self.range = 0
		self.hp_cost = 2

		self.tags = [Tags.Nature, Tags.Enchantment, Tags.Blood, Tags.Fire]
		self.level = 2

		self.upgrades['extra_damage'] = (6, 3)
		self.upgrades['duration'] = (7, 2)
		self.upgrades['holy_fury'] = (1, 3, "Holy Fury", "Boiling Blood also impacts holy abilities")
		self.upgrades['dark_fury'] = (1, 3, "Dark Fury", "Boiling Blood also impacts dark abilities")


	def get_description(self):
		return "All allied units gain stacking [{extra_damage}_damage:damage] bonus to their fire and physical abilities.\nLasts [{duration}_turns:duration].".format(**self.fmt_dict())

	def cast(self, x, y):

		for unit in self.caster.level.units:
			if not self.caster.level.are_hostile(self.caster, unit) and unit != self.caster:
				buff = BloodlustBuff(self)
				buff.extra_damage = self.get_stat('extra_damage')
				unit.apply_buff(buff, self.get_stat('duration'))

				# For the graphic
				unit.deal_damage(0, Tags.Fire, self)
				yield

from .BloodlustBuff import BloodlustBuff

