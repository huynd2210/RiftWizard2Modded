from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class FurnaceOfSorceryBuff(Buff):

	def __init__(self, spell):
		self.spell = spell
		Buff.__init__(self)

	def on_init(self):

		self.global_triggers[EventOnDamaged] = self.on_damage
		self.counter = 0
		self.counter_max = 100
		self.description = "Spawn a furnace hound for every 100 damage you deal with [sorcery]."

		self.imp_counter = 0
		self.imp_counter_max = 30

	def on_damage(self, evt):
		if not evt.source:
			return

		if not hasattr(evt.source, 'tags'):
			return

		if Tags.Sorcery not in evt.source.tags:
			return

		self.counter += evt.damage
		self.owner.level.show_effect(self.owner.x, self.owner.y, Tags.Fire)

		while self.counter >= self.counter_max:
			self.counter -= self.counter_max
			hound = FurnaceHound()
			apply_minion_bonuses(self.spell, hound)
			hound.buffs[1].radius = self.spell.get_stat('radius')

			if self.spell.get_stat('lasers'):
				grant_minion_spell(MagicMissile, hound, self.spell.caster, cool_down=4)

			hound = self.summon(hound, sort_dist=False)
			if hound:
				self.owner.level.show_path_effect(self.owner, hound, [Tags.Dark, Tags.Fire], minor=True)

		if self.spell.get_stat('smithy'):
			self.imp_counter += evt.damage

			while self.imp_counter >= self.imp_counter_max:
				self.imp_counter -= self.imp_counter_max
				imp = CopperImp()
				apply_minion_bonuses(self.spell, imp)

				imp = self.summon(imp, sort_dist=False)
				if imp:
					self.owner.level.show_path_effect(self.owner, imp, [Tags.Dark, Tags.Lightning], minor=True)

from .MagicMissile import MagicMissile

