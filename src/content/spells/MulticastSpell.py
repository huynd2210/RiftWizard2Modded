from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class MulticastSpell(Spell):

	def on_init(self):
		self.name = "Multicast"
		self.duration = 3
		self.copies = 1
		self.max_charges = 3
		self.multi_conjure = 0
		self.upgrades['copies'] = (1, 4)
		self.upgrades['duration'] = (4, 3)
		self.upgrades['max_charges'] = (4, 2)
		self.range = 0
		self.level = 7
		self.tags = [Tags.Enchantment, Tags.Arcane]

	def cast_instant(self, x, y):
		self.caster.apply_buff(MulticastBuff(self), self.get_stat('duration') + 1)

	def get_description(self):
		return ("Whenever you cast a [sorcery] spell, copy it.\n"
				"Lasts [{duration}_turns:duration]").format(**self.fmt_dict())

from .MulticastBuff import MulticastBuff

