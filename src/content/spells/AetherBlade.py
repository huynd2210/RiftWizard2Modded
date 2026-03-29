from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class AetherBlade(Upgrade):

	def on_init(self):
		self.name = "Aether Blade"
		self.description = "Whenever you cast a [Translocation] spell, gain a charge of Moon Glaive."
		self.global_triggers[EventOnSpellCast] = self.on_cast
		self.level = 3

	def on_cast(self, evt):
		if not evt.spell.caster == self.owner:
			return

		if not Tags.Translocation in evt.spell.tags:
			return

		if self.prereq.cur_charges >= self.prereq.get_stat('max_charges'):
			return

		self.prereq.cur_charges += 1


