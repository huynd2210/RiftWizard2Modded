from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class VoidBeamResistDebuff(Buff):

	def on_init(self):
		self.buff_type = BUFF_TYPE_CURSE
		self.color = Tags.Arcane.color
		self.name = "Arcane Vulnerability"
		self.stack_type = STACK_INTENSITY
		self.resists[Tags.Arcane] = -25


