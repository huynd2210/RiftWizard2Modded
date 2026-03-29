from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class Starbask(Buff):

	def on_init(self):
		self.global_triggers[EventOnDamaged] = self.on_damage
		self.name = "Starbask"

	def on_damage(self, evt):
		if evt.damage_type != Tags.Arcane:
			return

		if evt.damage < 2:
			return

		self.owner.heal(evt.damage // 2, self)


