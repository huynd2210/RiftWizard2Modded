from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class FarmiliarBuff(Buff):

	def __init__(self, summoner, tags):
		Buff.__init__(self)
		self.summoner = summoner
		self.tags = tags
		self.global_triggers[EventOnSpellCast] = self.on_spell_cast

	def on_spell_cast(self, evt):

		if evt.caster != self.summoner:
			return

		if Tags.Sorcery not in evt.spell.tags:
			return

		has_tag = False
		for tag in self.tags:
			if tag in evt.spell.tags:
				has_tag = True
		
		if not has_tag:
			return

		spell = type(evt.spell)()
		spell.cur_charges = 1
		spell.caster = self.owner
		spell.owner = self.owner
		spell.statholder = self.summoner

		if spell.can_cast(evt.x, evt.y):
			self.owner.level.act_cast(self.owner, spell, evt.x, evt.y)


