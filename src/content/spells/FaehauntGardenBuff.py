from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class FaehauntGardenBuff(Buff):

	def __init__(self, spell):
		Buff.__init__(self)
		self.name = "Faehaunt Gardener"
		self.buff_type = BUFF_TYPE_BLESS
		self.color = Tags.Arcane.color
		self.counter = 0
		self.counter_max = 50
		self.global_triggers[EventOnDamaged] = self.on_damaged
		self.spell = spell

		self.fly_counter = 0
		self.fly_counter_max = 15

	def on_damaged(self, evt):

		if evt.damage_type not in [Tags.Arcane, Tags.Lightning]:
			return

		if not evt.source or not evt.source.owner == self.owner:
			return

		self.counter += evt.damage
		while self.counter > self.counter_max:
			self.counter -= self.counter_max

			if self.spell.get_stat('glass'):
				butterfly = GlassButterfly()
			else:
				butterfly = ButterflyDemon()

			apply_minion_bonuses(self.spell, butterfly)
			bfly = self.summon(butterfly, target=evt.unit, sort_dist=False)
			if bfly:
				self.owner.level.show_path_effect(self.owner, bfly, [Tags.Arcane, Tags.Lightning], minor=True, inclusive=False)

		if self.spell.get_stat('flies'):
			self.fly_counter += evt.damage
			while self.fly_counter > self.fly_counter_max:
				self.fly_counter -= self.fly_counter_max
				flies = self.spell.get_fae_flies()
				apply_minion_bonuses(self.spell, flies)
				flies.turns_to_death = None
				flies = self.summon(flies)
				if flies:
					self.owner.level.show_path_effect(self.owner, flies, [Tags.Arcane], minor=True, inclusive=False)


