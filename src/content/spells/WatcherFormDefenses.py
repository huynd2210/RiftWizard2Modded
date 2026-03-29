from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class WatcherFormDefenses(Buff):

	def __init__(self, spell):
		Buff.__init__(self)
		self.spell = spell
		self.transform_asset = ['char', "watcher"]
		self.stack_type = STACK_TYPE_TRANSFORM
		self.resists[Tags.Physical] = 100
		self.resists[Tags.Lightning] = 100
		self.resists[Tags.Fire] = 75
		self.resists[Tags.Poison] = 100
		if self.spell.get_stat('void_watcher'):
			self.resists[Tags.Arcane] = 100
		elif self.spell.get_stat('pyrostatic_watcher'):
			self.resists[Tags.Fire] = 100
		self.color = Tags.Enchantment.color
		self.name = "Watcher Form"


