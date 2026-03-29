from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class CockatriceSkinSpell(Spell):

	def on_init(self):
		self.range = 0
		self.max_charges = 4
		self.name = "Basilisk Armor"
		self.duration = 10

		self.upgrades['max_charges'] = 4
		self.upgrades['duration'] = 5

		self.tags = [Tags.Enchantment, Tags.Nature, Tags.Arcane]
		self.level = 3

	def cast_instant(self, x, y):
		self.caster.apply_buff(CockatriceScaleArmorBuff(), self.get_stat('duration'))

	def get_description(self):
		return ("Whenever an enemy unit targets you with a spell or attack, that unit is [petrified] for [2:duration] turns.\n"
				"Lasts [{duration}_turns:duration].").format(**self.fmt_dict())


