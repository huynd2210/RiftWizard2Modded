from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class ArmageddonArmorBuff(Buff):

	def __init__(self, spell):
		Buff.__init__(self)
		self.spell = spell

	def on_init(self):
		self.name = "Armor of Armageddon"
		self.color = Tags.Chaos.color
		self.description = "25 chaos resist. Damages enemies that damage buffed unit 2 damage per chaos type."

		self.resists[Tags.Fire] = 25
		self.resists[Tags.Lightning] = 25
		self.resists[Tags.Physical] = 25

		self.owner_triggers[EventOnDamaged] = self.on_damaged

	def on_damaged(self, evt):
		if evt.source.owner != self.owner: #self-damaging spells would kill units
			for tag in [Tags.Fire, Tags.Lightning, Tags.Chaos]:
				evt.source.owner.deal_damage(2, tag, self.spell)


