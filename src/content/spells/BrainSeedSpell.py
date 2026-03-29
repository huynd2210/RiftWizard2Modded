from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class BrainSeedSpell(Spell):

	def on_init(self):
		self.name = "Psychic Seedling"
		self.level = 3
		self.max_charges = 5
		self.tags = [Tags.Conjuration, Tags.Arcane, Tags.Nature]

		# upgrade: 5 seeds instead of 1.  4SP.
		# upgrade: Parasitic Growth: can cast on an enemy, deals 1 arcane damage until that enemy dies and then sprouds as a tree with hp = enemy max hp. 1SP.
		# upgrade: Eternal Forest: summon an immortal bush.  7SP.

		self.upgrades['psychic_forest'] = (1, 6, "Psychic Fields", "Plant 5 seedlings instead of 1")
		self.upgrades['eternal_forest'] = (1, 8, "Immortal Forest", "Grow an Immortal Seedling instead of a normal one.")
		self.upgrades['parasite'] = (1, 4, "Parasitic Growth", "May target an enemy instead of an empty tile.  Targeted enemy takes [1_arcane:arcane] damage per turn for 25 turns.  If the enemy dies, if it had 40 or more max hp, spawn a brain tree where it died.") 

	def get_description(self):
		return "Plant a brain bush seedling.  It will eventually mature into a forest of brain bushes."

	def can_cast(self, x, y):
		unit = self.owner.level.get_unit_at(x, y)
		if unit:
			return self.get_stat('parasite')

		return Spell.can_cast(self, x, y)

	def cast_instant(self, x, y):

		target = self.owner.level.get_unit_at(x, y)
		if target and self.get_stat('parasite'):
			target.apply_buff(BrainSeedParasiteBuff(self), self.get_stat('duration', base=25))
			return


		num_units = 1
		if self.get_stat('psychic_forest'):
			num_units = self.get_stat('num_summons', base=5)

		for i in range(num_units):
			unit = BrainSapling()

			if self.get_stat('eternal_forest'):
				BossSpawns.apply_modifier(BossSpawns.Immortal, unit)

			apply_minion_bonuses(self, unit)

			self.summon(unit, target=(Point(x, y)))


	def get_extra_examine_tooltips(self):
		return [BrainSapling(), BrainBush()] + self.spell_upgrades

from .BrainSeedParasiteBuff import BrainSeedParasiteBuff

