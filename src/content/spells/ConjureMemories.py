from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class ConjureMemories(Spell):

	def on_init(self):
		self.tags = [Tags.Arcane, Tags.Conjuration]
		self.name = "Conjure Memories"
		self.max_charges = 1
		self.range = 0
		self.level = 4

		self.charges_regained = 1
		self.upgrades['charges_regained'] = (1, 2)
		self.upgrades['max_charges'] = (1, 2)

	def get_description(self):
		return "Regain a charge of each of your conjuration spells"

	def cast_instant(self, x, y):

		for s in self.caster.spells:

			if s == self:
				continue

			if Tags.Conjuration not in s.tags:
				continue

			s.cur_charges += self.get_stat('charges_regained')
			s.cur_charges = min(s.get_stat('max_charges'), s.cur_charges)


