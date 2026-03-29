from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class FlamingSwordBuff(Buff):

	def __init__(self, spell):
		self.spell = spell
		Buff.__init__(self)
		self.color = Tags.Holy.color
		self.name = "Flaming Sword"

	def on_applied(self, owner):
		self.spell_slot = self.owner.spells.index(self.spell)
		self.owner.spells[self.spell_slot] = FlamingSwordSwing(self.spell)
		
		# Hack
		self.owner.spells[self.spell_slot].caster = self.owner

	def on_unapplied(self):
		self.owner.spells[self.spell_slot] = self.spell

from .FlamingSwordSwing import FlamingSwordSwing

