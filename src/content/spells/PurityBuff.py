from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class PurityBuff(Buff):

	def on_init(self):
		self.name = "Purity"
		self.description = "Immune to debuffs."
		self.color = Tags.Holy.color
		self.asset = ['status', 'purity']

	def on_applied(self, owner):
		self.owner.debuff_immune = True

	def on_unapplied(self):
		self.owner.debuff_immune = False


