from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class EternalDarknessUpgrade(Upgrade):

	def on_init(self):
		self.name = "Eternal Darkness"
		self.description = "Every 200 dark damage dealt, gain a charge."
		self.global_triggers[EventOnDamaged] = self.on_damage
		self.damage_counter = 0
		self.level = 3

	def on_damage(self, evt):
		if evt.damage_type == Tags.Dark:
			self.damage_counter += evt.damage
		if self.damage_counter >= 200:
			self.damage_counter -= 200
			darkness_spell = self.owner.get_spell(Darkness)
			darkness_spell.cur_charges = min(darkness_spell.cur_charges + 1, darkness_spell.get_stat('max_charges'))

from .Darkness import Darkness

