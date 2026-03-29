from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class IcicleHarvest(Upgrade):

	def on_init(self):
		self.name = "Icicle Harvest"
		self.description = "Whenever a frozen enemy dies to [ice] damage, regain a charge of Icicle."
		self.global_triggers[EventOnDeath] = self.on_death
		self.level = 2

	def on_death(self, evt):
		if not are_hostile(self.owner, evt.unit):
			return

		if not evt.unit.has_buff(FrozenBuff):
			return

		if self.prereq.cur_charges >= self.prereq.get_stat('max_charges'):
			return

		if not evt.damage_event or evt.damage_event.damage_type != Tags.Ice:
			return

		self.prereq.cur_charges += 1

from .Icicle import Icicle

