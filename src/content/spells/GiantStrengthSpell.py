from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class GiantStrengthSpell(Spell):

	def on_init(self):
		self.name = "Stone Giant Form"
		self.duration = 15
		self.max_charges = 9
		self.damage = 25
		self.range = 0

		self.tags = [Tags.Nature, Tags.Enchantment]
		self.level = 2

		self.upgrades['damage'] = (15, 2)
		self.upgrades['duration'] = (15, 1)

	def get_description(self):
		return "Temporarily gain physical resistance and the ability to hurl boulders."

	def cast(self, x, y):
		buff = GiantStrengthBuff()
		buff.damage = self.get_stat('damage')
		self.caster.apply_buff(buff, self.get_stat('duration'))
		yield

from .GiantStrengthBuff import GiantStrengthBuff

