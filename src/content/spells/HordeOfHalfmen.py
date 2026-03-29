from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class HordeOfHalfmen(Spell):

	def on_init(self):
		self.name = "Horde of Halfmen"
		
		self.tags = [Tags.Nature, Tags.Blood, Tags.Conjuration]
		self.level = 8

		self.hp_cost = 99

		self.num_summons = 5

		# Bases for %age bonuses
		self.minion_health = 20
		self.minion_damage = 9

		self.range = 9

		self.upgrades['trollblooded'] = (1, 5, "Trollblooded Halfmen", "Summons are [Trollblooded:nature].")
		self.upgrades['metallic'] = (1, 6, "Metallic Halfmen", "Summons are [Metallic:metallic].")
		self.upgrades['burning'] = (1, 7, "Burning Halfmen", "Summons are [Burning:fire].")

	def tooltip_monster(self, modifier, unit):
		unit = unit()
		BossSpawns.apply_modifier(modifier, unit)
		apply_minion_bonuses(self, unit)
		return unit

	def get_description(self):
		return "Summons [{num_summons}:num_summons] Satyr and [{num_summons}:num_summons] Minotaurs.".format(**self.fmt_dict())

	def get_extra_examine_tooltips(self):
		return [Satyr(), Minotaur(),
                self.spell_upgrades[0], self.tooltip_monster(BossSpawns.Trollblooded, Satyr), self.tooltip_monster(BossSpawns.Trollblooded, Minotaur),
				self.spell_upgrades[1], self.tooltip_monster(BossSpawns.Metallic, Satyr), self.tooltip_monster(BossSpawns.Metallic, Minotaur),
				self.spell_upgrades[2], self.tooltip_monster(BossSpawns.Flametouched, Satyr), self.tooltip_monster(BossSpawns.Flametouched, Minotaur)]

	def cast(self, x, y):
		for i in range(self.get_stat('num_summons')):
			for unit in [Satyr(), Minotaur()]:
			
				if self.get_stat('trollblooded'):
					BossSpawns.apply_modifier(BossSpawns.Trollblooded, unit)
				if self.get_stat('metallic'):
					BossSpawns.apply_modifier(BossSpawns.Metallic, unit)
				if self.get_stat('burning'):
					BossSpawns.apply_modifier(BossSpawns.Flametouched, unit)
			
				apply_minion_bonuses(self, unit)
				monster = self.summon(unit, target=Point(x, y), radius=7)

				# Todo: use "Nature" effect instead of poison
				if monster:
					self.owner.level.show_path_effect(self.caster, monster, [Tags.Blood, Tags.Poison], minor=True)

				yield


