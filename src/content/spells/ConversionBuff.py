from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class ConversionBuff(Buff):

	def on_init(self):
		self.name = "Mercy"
		self.color = Tags.Holy.color
		self.stacks = 0

	def on_advance(self):
		if self.stacks >= self.owner.max_hp and self.owner.team != self.spell.caster.team:
			self.owner.team = self.spell.caster.team


