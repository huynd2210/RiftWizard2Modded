from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class ChaosCast(Upgrade):

	def on_init(self):
		self.level = 4
		self.name = "Pyrostatic Chaos"
		self.description = "Whenever you cast a [chaos] spell, cast Pyrostatic Curse at that position."
		self.owner_triggers[EventOnSpellCast] = self.on_cast

	def on_cast(self, evt):
		if (not Tags.Chaos in evt.spell.tags) or (isinstance(evt.spell, PyrostaticHexSpell)):
			return

		spell = self.owner.get_or_make_spell(PyrostaticHexSpell)
		self.owner.level.act_cast(self.owner, spell, evt.x, evt.y, pay_costs=False)

from .PyrostaticHexSpell import PyrostaticHexSpell

