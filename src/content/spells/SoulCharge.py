from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class SoulCharge(Buff):

	def on_init(self):
		self.name = "Soulcharge"
		self.buff_type = BUFF_TYPE_BLESS
		self.color = Tags.Dark.color
		self.spell_bonuses[DeathBolt]['damage'] = 3
		self.stack_type = STACK_INTENSITY

from .DeathBolt import DeathBolt

