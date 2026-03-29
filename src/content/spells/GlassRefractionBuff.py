from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class GlassRefractionBuff(Buff):

	def on_init(self):
		self.global_triggers[EventOnSpellCast] = self.on_spell

	def on_spell(self, evt):
		# I dont think this buff should ever be on a unit without a source but who knows
		if not self.owner.source:
			return

		if evt.caster != self.owner.source.owner:
			return

		if Tags.Enchantment not in evt.spell.tags:
			return

		enchantment_spell = type(evt.spell)()
		enchantment_spell.statholder = self.owner.source.owner
		enchantment_spell.owner = self.owner
		enchantment_spell.caster = self.owner
	
		self.owner.level.act_cast(self.owner, enchantment_spell, self.owner.x, self.owner.y, pay_costs=False, instant=True)


