from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class MeltBuff(Buff):

	def __init__(self, spell):
		self.spell = spell
		Buff.__init__(self)

	def on_init(self):
		self.resists[Tags.Physical] = -100
		if self.spell.get_stat('ice_resist'):
			self.resists[Tags.Ice] = -100
		self.stack_type = STACK_DURATION
		self.color = Color(255, 100, 100)
		self.name = "Armor Melted"
		self.buff_type = BUFF_TYPE_CURSE


