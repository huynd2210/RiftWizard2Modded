from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class WovenSorcerySpell(Spell):

	def on_init(self):
		self.max_charges = 4
		self.duration = 20
		self.name = "Weave Sorcery"
		self.tags = [Tags.Sorcery, Tags.Enchantment]
		self.level = 4
		self.range = 0
		self.upgrades['duration'] = (20, 3)

	def get_description(self):
		return "Your sorcery and enchantment spells get +3 damage for each enchantment spell you know and +1 duration for each sorcery spell you know.  Lasts 20 turns."

	def cast_instant(self, x, y):
		self.caster.apply_buff(WovenSorceryBuff(), self.get_stat('duration'))

from .WovenSorceryBuff import WovenSorceryBuff

