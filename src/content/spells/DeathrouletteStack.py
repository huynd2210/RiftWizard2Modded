from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class DeathrouletteStack(Buff):

	def on_init(self):
		self.name = "Roulette"
		self.stack_type = STACK_INTENSITY
		self.color = Tags.Dark.color


