from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class HydraReclamationUpgrade(Upgrade):

	def on_init(self):
		self.name = "Hydra Reclamation"
		self.description = "Whenever a Frostfire Hydra expires, regain a charge of Frostfire Hydra."
		self.global_triggers[EventOnDeath] = self.on_death
		self.level = 2

	def on_death(self, evt):
		if evt.unit.source == self.owner.get_spell(SummonFrostfireHydra) and evt.unit.turns_to_death == 0:
			self.owner.get_spell(SummonFrostfireHydra).cur_charges = min(self.owner.get_spell(SummonFrostfireHydra).cur_charges+1, self.owner.get_spell(SummonFrostfireHydra).max_charges)

from .SummonFrostfireHydra import SummonFrostfireHydra

