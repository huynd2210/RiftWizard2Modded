from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class PenetratingGazeBuff(Buff):

	def on_init(self):
		self.name = "Electrified"
		self.color = Tags.Lightning.color
		self.resists[Tags.Lightning] = -50
		self.stack_type = STACK_REPLACE
		self.asset = ['status', 'amplified_lightning']


