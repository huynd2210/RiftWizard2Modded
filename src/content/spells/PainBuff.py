from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class PainBuff(GlobalAttrBonus):

	def __init__(self, bonus, self_damage):
		GlobalAttrBonus.__init__('damage', bonus)
		self.self_damage = self_damage

	def on_applied(self, owner):
		self.owner_triggers[EventOnMoved] = self.on_moved

	def advance(self):
		owner.deal_damage(self_damage, Tags.Dark, self)

	def on_moved(self):
		self.owner.remove_buff(self)


