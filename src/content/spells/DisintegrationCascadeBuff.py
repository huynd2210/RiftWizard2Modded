from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class DisintegrationCascadeBuff(Buff):

	def __init__(self, spell):
		Buff.__init__(self)
		self.name = "Disintegrator"
		self.buff_type = BUFF_TYPE_BLESS
		self.color = Tags.Arcane.color
		self.counter = 0
		self.counter_max = 30
		self.global_triggers[EventOnDamaged] = self.on_damaged
		self.spell = spell

	def on_damaged(self, evt):

		if evt.damage_type not in [Tags.Arcane, Tags.Dark]:
			return

		self.counter += evt.damage
		while self.counter > self.counter_max:
			self.counter -= self.counter_max
			enemies = [u for u in self.owner.level.units if are_hostile(u, self.owner)]
			for e in enemies:
				e.deal_damage(1, Tags.Physical, self)


