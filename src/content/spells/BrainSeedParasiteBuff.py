from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class BrainSeedParasiteBuff(Buff):

	def __init__(self, spell):
		self.spell = spell
		Buff.__init__(self)
		self.asset = ['status', 'brain_seed']
		self.color = Tags.Arcane.color
		self.name = "Psychic Parasite"
		self.buff_type = BUFF_TYPE_CURSE
		self.owner_triggers[EventOnDeath] = self.on_death

	def on_advance(self):
		self.owner.deal_damage(self.spell.get_stat('damage', base=1), Tags.Arcane, self.spell)

	def on_death(self, evt):
		if self.owner.max_hp < 40:
			return
		self.owner.level.queue_spell(self.do_summon())

	def do_summon(self):
		unit = BrainBush()
		apply_minion_bonuses(self.spell, unit)
		self.spell.summon(unit, target=self.owner)
		yield


