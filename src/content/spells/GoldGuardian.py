from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class GoldGuardian(Upgrade):

	def on_init(self):
		self.prereq = SummonGoldDrakeSpell
		self.name = "Golden Crusade"
		self.level = 2
		self.description = "Gain a free charge of Gold Drake whenever you enter a rift containing atleast 1 [undead] or [demon] unit."
		self.owner_triggers[EventOnUnitAdded] = self.on_unit_add

	def on_unit_add(self, evt):
		for u in self.owner.level.units:
			if Tags.Undead in u.tags or Tags.Demon in u.tags:
				if self.prereq.cur_charges < self.prereq.get_stat('max_charges'):
					self.prereq.cur_charges += 1
					return

from .SummonGoldDrakeSpell import SummonGoldDrakeSpell

