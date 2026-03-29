from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class PillarDisruptionDebuff(Buff):

	def on_init(self):
		self.name = "Flammable"
		self.color = Tags.Fire.color
		self.resists[Tags.Fire] = -50
		self.stack_type = STACK_DURATION
		self.buff_type = BUFF_TYPE_CURSE
		self.asset = ['status', 'amplified_fire']


