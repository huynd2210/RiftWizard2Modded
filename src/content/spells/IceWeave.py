from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class IceWeave(Spell):

	def on_init(self):
		self.name = "Ice Weave"
		self.level = 3
		self.tags = [Tags.Enchantment, Tags.Ice]
		self.max_charges = 4
		self.range = 0

		self.duration = 4

		self.upgrades['duration'] = (2, 3)
		self.upgrades['max_charges'] = (4, 3)

	def get_description(self):
		return ("All [frozen] enemies are [frozen] for an additional [{duration}_turns:duration].").format(**self.fmt_dict())

	def cast_instant(self, x, y):
		for u in self.caster.level.units:
			if not are_hostile(self.caster, u):
				continue

			buff = u.get_buff(FrozenBuff)
			if not buff:
				continue

			buff.turns_left += 4
			u.deal_damage(0, Tags.Ice, self)


