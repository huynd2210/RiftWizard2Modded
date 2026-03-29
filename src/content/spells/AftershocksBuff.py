from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class AftershocksBuff(Buff):

	def on_init(self):
		self.name = "Aftershocks"
		self.buff_type = BUFF_TYPE_BLESS
		self.color = Tags.Nature.color
		self.spell_bonuses[EarthquakeSpell]['radius'] = 2
		self.stack_type = STACK_INTENSITY

from .EarthquakeSpell import EarthquakeSpell

