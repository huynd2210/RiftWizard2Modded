from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class PainSpell(Spell):

	def on_init(self):
		self.name = "Power of Pain"
		self.range = 0
		self.max_charges = 6
		self.bonus = 7
		self.tags = [Tags.Dark, Tags.Enchantment]
		self.level = 4

		self.self_damage = 4
		self.upgrades['max_charges'] = 6
		self.upgrades['bonus'] = (5, 2)
		self.upgrades['self_damage'] = (-2, 3)

	def cast_instant(self, x, y):
		self.caster.apply_buff(PainBuff(self.bonus))

	def get_description(self):
		return "Your spells deal +%d damage.  Each turn you take %d dark damage.  Ends when you move." % (self.bonus, self.self_damage)

from .PainBuff import PainBuff

