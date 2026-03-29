from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class HolyShieldBuff(Buff):

	def __init__(self, resist, resist_tags, thorns=False):
		Buff.__init__(self)
		self.name = "Holy Armor"
		self.buff_type = BUFF_TYPE_BLESS
		self.resist_tags = resist_tags
		self.thorns = thorns
		self.owner_triggers[EventOnDamaged] = self.on_damaged
		
		for tag in self.resist_tags:
			self.resists[tag] = resist

	def on_damaged(self, evt):
		if self.thorns:
			if evt.source.owner and are_hostile(evt.source.owner, self.owner):
				evt.source.owner.deal_damage(7, Tags.Lightning, self)


