from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class MeltFlame(Upgrade):

	def on_init(self):
		self.level = 4
		self.name = "White Flame"
		self.description = "Whenever you cast a [fire] or [chaos] spell other than Melt targeting an enemy unit, melt is also cast at that target."
		self.owner_triggers[EventOnSpellCast] = self.on_cast

	def on_cast(self, evt):
		if Tags.Fire not in evt.spell.tags and Tags.Chaos not in evt.spell.tags:
			return

		if isinstance(evt.spell, MeltSpell):
			return 
		
		unit = self.owner.level.get_unit_at(evt.x, evt.y)
		if not unit:
			return

		if not are_hostile(self.owner, unit):
			return

		spell = self.owner.get_spell(MeltSpell)
		if not spell:
			return # Impossible?

		self.owner.level.act_cast(self.owner, spell, evt.x, evt.y, pay_costs=False)

from .MeltSpell import MeltSpell

