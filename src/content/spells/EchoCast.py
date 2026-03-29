from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class EchoCast(Buff):

	def __init__(self, spell):
		Buff.__init__(self)
		self.spell = spell
		self.name = "Echo Cast " + spell.name
		self.description = "Recast " + spell.name + (" in %d turns." % self.turns_left)
		self.color = spell.tags[0].color
		self.stack_type = STACK_INTENSITY

	def on_advance(self):
		self.description = "Recast " + self.spell.name + (" in %d turns." % self.turns_left)

	def on_unapplied(self):
		self.owner.level.queue_spell(self.spell.cast(self.owner.x, self.owner.y, is_echo=True))


