from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class RefreezeBuff(Buff):

	def on_init(self):
		self.name = "Refreezing"
		self.color = Tags.Ice.color
		self.buff_type = BUFF_TYPE_CURSE

	def on_advance(self):
		self.has_buff = False
		if self.owner.get_buff(FrozenBuff):
			buff = self.owner.get_buff(FrozenBuff)
			buff.turns_left += 1
		else:
			self.owner.apply_buff(FrozenBuff(), 1)


