from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class AetherSicknessBuff(Buff):

	def on_init(self):
		self.name = "Aether Poison"
		self.buff_type = BUFF_TYPE_CURSE
		self.color = Tags.Arcane.color
		self.damage = 1
		self.resists[Tags.Arcane] = -50

	def on_advance(self):
		self.owner.deal_damage(self.damage, Tags.Arcane, self)


