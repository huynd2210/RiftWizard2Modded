from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class FlamingSwordSpell(Spell):

	def on_init(self):

		self.name = "Flaming Sword"
		self.description = "Wield a flaming sword.  The sword can be swung at adjacent enemies dealing fire and holy damage."
		self.duration = 15
		self.max_charges = 4

		self.tags = [Tags.Holy, Tags.Fire, Tags.Enchantment]
		self.level = 2
		self.range = 0

		self.damage = 14

		self.upgrades['damage'] = (14, 4)
		self.upgrades['duration'] = (30, 3)

	def cast_instant(self, x, y):
		self.caster.apply_buff(FlamingSwordBuff(self), self.get_stat('duration'))

from .FlamingSwordBuff import FlamingSwordBuff

