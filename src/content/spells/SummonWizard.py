from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class SummonWizard(Spell):

	def on_init(self):
		self.name = "Summon Wizard"
		self.tags = [Tags.Conjuration, Tags.Arcane]
		self.level = 8
		self.max_charges = 1

		# Upgrades
		#  Clay Wizard - 5 SP CLAY
		#  Ghost Wizard - 5 SP GHOST
		#  Wizard Council - 8 SP SUMMON 3NUMSMMONS

		self.upgrades['clay_wizard'] = (1, 6, "Clay Wizard", "The summoned wizards are made of clay")
		self.upgrades['ghost_wizard'] = (1, 5, "Ghost Wizard", "The summoned wizards are ghostly")
		self.upgrades['wizard_army'] = (1, 9, "Wizard Gang", "Summon [3:num_summons] wizards")

		#  Affinity - always summon a wizard with a tag matching your most common spell (skill?) tag

	def get_description(self):
		return "Summons a random wizard."

	def cast_instant(self, x, y):
		import RareMonsters  # GROSS.  But neccecary.

		number_summoned = 1 if not self.get_stat('wizard_army') else self.get_stat('num_summons', base=3)

		for i in range(number_summoned):
			wizard = random.choice(RareMonsters.all_wizards)[0]()  

			if self.get_stat('clay_wizard'):
				BossSpawns.apply_modifier(BossSpawns.Claytouched, wizard)

			if self.get_stat('ghost_wizard'):
				BossSpawns.apply_modifier(BossSpawns.Ghostly, wizard)

			self.summon(wizard, target=Point(x, y))


