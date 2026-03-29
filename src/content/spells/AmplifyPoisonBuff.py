from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class AmplifyPoisonBuff(Buff):

	def __init__(self, spell):
		self.spell = spell
		Buff.__init__(self)

	def on_init(self):
		self.name = "Amplified Poison"
		self.asset = ['status', 'amplified_poison']
		self.stack_type = STACK_DURATION
		self.buff_type = BUFF_TYPE_CURSE
		self.color = Tags.Poison.color
		self.resists[Tags.Poison] = -self.spell.get_stat('resistance_debuff')


