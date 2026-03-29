from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class CloudArmorBuff(Buff):

	def on_applied(self, owner): 
		self.resists[Tags.Lightning] = 100
		self.resists[Tags.Physical] = 50
		self.color = Color(215, 215, 255)
		self.buff_type = BUFF_TYPE_BLESS

	def on_advance(self):
		self.owner.deal_damage(-self.hp_regen, Tags.Heal, self)


