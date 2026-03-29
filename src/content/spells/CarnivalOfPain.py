from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class CarnivalOfPain(Spell):

	def on_init(self):

		self.name = "Carnival of Pain"
		self.tags = [Tags.Dark, Tags.Chaos, Tags.Enchantment]
		self.level = 4
		self.max_charges = 2
		self.duration = 4
		self.num_targets = 3

		self.range = 0

		self.kills = 0

		self.upgrades['lifesteal'] = (1, 5, "Lifesteal", "You heal for 50% of all damage dealt by this spell.")
		self.upgrades['death_power'] = (1, 5, "Death Power", "If the damage killed the enemy, the bolt coming out of that enemy deals 2x damage.")
		self.upgrades['summon_tormentor'] = (1, 8, "Torment", "Every 3 kills casts your Fiery Tormentor spell where the slain enemy was.")

	def get_description(self):
		return ("Whenever an enemy takes [physical], [fire], or [lightning] damage, the [{num_targets}:num_targets] nearest enemies take that much dark damage.\n"
				"Lasts [{duration}_turns:duration].").format(**self.fmt_dict())

	def cast_instant(self, x, y):
		self.caster.apply_buff(CarnivalOfPainBuff(self), self.get_stat('duration'))

from .CarnivalOfPainBuff import CarnivalOfPainBuff

