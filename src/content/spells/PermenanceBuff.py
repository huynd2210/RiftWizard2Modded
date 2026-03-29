from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class PermenanceBuff(Buff):

	def on_init(self):
		' '
		self.global_bonuses['minion_duration'] = 5
		self.global_bonuses['duration'] = 5
		self.name = "Permanence"
		self.color = Tags.Enchantment.color
		self.buff_type = BUFF_TYPE_BLESS
		self.asset = ['status', 'permenance']


