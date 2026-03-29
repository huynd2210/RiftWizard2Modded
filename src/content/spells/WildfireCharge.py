from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class WildfireCharge(Buff):

	def on_init(self):
		self.name = "Wildfire"
		self.buff_type = BUFF_TYPE_BLESS
		self.color = Tags.Fire.color
		self.spell_bonuses[Flameblast]['range'] = 1
		self.stack_type = STACK_INTENSITY

from .Flameblast import Flameblast

