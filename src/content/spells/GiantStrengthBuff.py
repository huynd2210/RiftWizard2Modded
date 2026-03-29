from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class GiantStrengthBuff(Buff):

	def on_applied(self, owner):
		hurl_boulder = SimpleRangedAttack(name="Hurl Boulder", damage=self.damage, range=6, damage_type=Tags.Physical)
		hurl_boulder.max_charges = 50
		self.spells = [hurl_boulder]
		self.resists[Tags.Physical] = 50
		self.color = Tags.Enchantment.color
		self.name = "Giant Strength"
		self.buff_type = BUFF_TYPE_BLESS
		self.asset = ['status', 'giant_form']


