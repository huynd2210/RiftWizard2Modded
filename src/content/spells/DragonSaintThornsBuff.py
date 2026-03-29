from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class DragonSaintThornsBuff(Buff):

	def __init__(self, spell):
		self.spell = spell
		Buff.__init__(self)

	def on_init(self):
		self.name = "Dragon Saint"
		self.color = Tags.Holy.color
		self.description = "Deal 14 [holy_damage:holy] to anything that deals damage to the unit."
		self.owner_triggers[EventOnDamaged] = self.on_damaged

	def on_damaged(self, evt):
		if evt.source.owner:
			evt.source.owner.deal_damage(self.spell.get_stat('damage', base=14), Tags.Holy, self)


