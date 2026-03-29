from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class ChaosBuddiesNew(Upgrade):

	def on_init(self):
		self.name = "Endless Swarm"
		self.description = "Every 9 turns, passively summon an imp"
		self.counter = 10
		self.level = 4

	def on_advance(self):
		self.counter -= 1
		spells = [s for s in self.owner.spells if isinstance(s, ImpGateSpell)]
		
		if not spells:
			return

		spell = spells[0]

		if self.counter <= 0:
			imp = random.choice(spell.get_imp_choices())()
			self.summon(imp)
			self.counter = 10

from .ImpGateSpell import ImpGateSpell

