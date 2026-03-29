from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class HungryIceWallBuff(Buff):

	def on_init(self):
		self.name = "Hungry Wall"
		self.description = "+1 minion duration whenever an enemy dies of ice damage"
		self.global_triggers[EventOnDeath] = self.on_death

	def on_death(self, evt):
		if not evt.damage_event:
			return

		if evt.damage_event.damage_type == Tags.Ice and are_hostile(self.owner, evt.unit):
			self.owner.turns_to_death += 1


