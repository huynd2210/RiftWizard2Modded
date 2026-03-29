from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class CrystalEyesBuff(Buff):

	def on_init(self):
		self.name = "Crystal Eyes"
		self.description = "Deal additional 50% Arcane damage"
		self.color = Tags.Arcane.color
		self.global_triggers[EventOnDamaged] = self.on_damaged

	def on_damaged(self, evt):
		if evt.source.owner == self.owner and evt.source != self:
			self.owner.level.deal_damage(evt.unit.x, evt.unit.y, evt.damage//2, Tags.Arcane, self)


