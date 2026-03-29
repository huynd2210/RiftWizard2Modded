from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class RegenShieldsBuff(Buff):

	def on_init(self):
		self.name = "Regenerating Shields"
		self.description = "Regenerate 2 SH per turn up to 4 SH."
		self.color = Tags.Arcane.color

	def on_advance(self):
		if self.owner.shields < 2:
			self.owner.add_shields(2 - self.owner.shields)


