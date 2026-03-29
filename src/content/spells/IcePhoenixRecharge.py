from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class IcePhoenixRecharge(Upgrade):

	def on_init(self):
		self.name = "Snow Feathers"
		self.description = "Every 150 damage, return a charge of your Ice Phoenix spell."
		self.owner_triggers[EventOnUnitAdded] = self.on_unit_added
		self.global_triggers[EventOnDamaged] = self.on_damage
		self.level = 4
		self.damage_dealt = 0

	def on_unit_added(self, evt):
		self.damage_dealt = 0

	def on_damage(self, evt):
		if isinstance(evt.source, BlizzardSpell):
			self.damage_dealt += evt.damage
			while self.damage_dealt >= 150:
				self.damage_dealt -= 150
				for s in self.owner.spells:
					if isinstance(s, SummonIcePhoenix):
						s.cur_charges += 1
						s.cur_charges = min(s.cur_charges, s.max_charges)

from .BlizzardSpell import BlizzardSpell
from .SummonIcePhoenix import SummonIcePhoenix

