from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class FlameRiftSummonBuff(Buff):

	def __init__(self, spell):
		Buff.__init__(self)
		self.spell = spell

	def on_init(self):
		self.name = "Flame Rift"
		self.color = Tags.Fire.color
		self.dmg_dealt = 0
		self.summon_threshold = 20
		self.description = "%d damage until next Flame Rift" % (self.summon_threshold - self.dmg_dealt)

	def on_advance(self):
		while self.dmg_dealt >= self.summon_threshold:
			self.dmg_dealt -= self.summon_threshold
			unit = FireSpawner()
			unit.turns_to_death = self.spell.get_stat('minion_duration', base=10)
			self.summon(unit, target=self.owner)
		self.description = "%d damage until next Flame Rift" % (self.summon_threshold - self.dmg_dealt)


