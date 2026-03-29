from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class SpiritHarvestUpgrade(Upgrade):

	def __init__(self, spell):
		Upgrade.__init__(self)
		self.spell = spell

	def on_init(self):
		self.name = "Spirit Harvest"
		self.description = "For every 75 damage dealt by Lightning Storm, summon a Storm Spirit."
		self.global_triggers[EventOnDamaged] = self.on_damaged
		self.global_triggers[EventOnUnitAdded] = self.on_unit_added

		self.level = 4

		self.dmg_dealt = 0
		self.threshold = 75

	def on_unit_added(self, evt):
		if evt.unit == self.owner:
			self.dmg_dealt = 0

	def on_damaged(self, evt):
		if evt.source == self.spell:
			self.dmg_dealt += evt.damage
		
		while self.dmg_dealt >= self.threshold:
			self.dmg_dealt -= self.threshold
			self.summon(StormSpirit(), target=self.spell.caster)


