from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class ScaleHarvestUpgrade(Upgrade):

	def on_init(self):
		self.name = "Scale Harvest"
		self.description = "For every 6 allied dragons that die, gain a charge of Wyrm Eggs."
		self.level = 4
		self.global_triggers[EventOnDeath] = self.on_death
		self.global_triggers[EventOnUnitAdded] = self.on_unit_added
		self.deaths = 0
		self.threshold = 6

	def on_unit_added(self, evt):
		if evt.unit.is_player_controlled:
			self.deaths = 0

	def on_death(self, evt):
		if Tags.Dragon in evt.unit.tags and not are_hostile(evt.unit, self.owner):
			self.deaths += 1
		while self.deaths >= self.threshold:
			self.deaths -= self.threshold
			wyrm_eggs = self.owner.get_spell(WyrmEggs)
			wyrm_eggs.cur_charges = min(wyrm_eggs.cur_charges + 1, wyrm_eggs.get_stat('max_charges'))

from .WyrmEggs import WyrmEggs

