from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class ToxicSpore(Spell):

	def on_init(self):
		self.name = "Toxic Spores"

		self.level = 2
		self.tags = [Tags.Conjuration, Tags.Nature]
		self.range = 8
		self.max_charges = 16	

		example = GreenMushboom()
		self.minion_health = example.max_hp
		self.minion_damage = example.spells[0].damage

		self.num_summons = 2
		self.minion_range = 2
		self.upgrades['num_summons'] = (2, 3)
		self.upgrades['grey_mushboom'] = (1, 2, "Grey Mushbooms", "Summon grey mushbooms instead, which apply stun instead of poison.", "color")
		self.upgrades['red_mushboom'] = (1, 5, "Red Mushbooms", "Summon red mushbooms instead, which do not apply poison but deal fire damage", "color")
		self.upgrades['glass_mushboom'] = (1, 6, "Glass Mushbooms", "Summon glass mushbooms instead, which apply glassify instead of poison", "color")


	def get_description(self):
		return ("Summons [{num_summons}:num_summons] Mushbooms.\n"
				"Mushbooms have [{minion_health}_HP:minion_health].\n"
				"Mushbooms have a ranged attack dealing [{minion_damage}_poison:poison] damage and inflicting [4_turns:duration] of [poison].\n"
				"Mushbooms inflict [12_turns:duration] of [poison] on units in melee range when they die.").format(**self.fmt_dict())

	def cast(self, x, y):
		for i in range(self.get_stat('num_summons')):
			mushboom = self.GreenMushboom()
			if self.get_stat('grey_mushboom'):
				mushboom = self.GreyMushboom()
			if self.get_stat('red_mushboom'):
				mushboom = self.RedMushboom()
			if self.get_stat('glass_mushboom'):
				mushboom = self.GlassMushboom()
			self.summon(mushboom, target=Point(x, y))
			yield

	def GreenMushboom(self):
		mushboom = GreenMushboom()
		apply_minion_bonuses(self, mushboom)
		return mushboom

	def GreyMushboom(self):
		mushboom = GreyMushboom()
		apply_minion_bonuses(self, mushboom)
		return mushboom

	def RedMushboom(self):
		mushboom = RedMushboom()
		apply_minion_bonuses(self, mushboom)
		return mushboom

	def GlassMushboom(self):
		mushboom = GlassMushboom()
		apply_minion_bonuses(self, mushboom)
		return mushboom

	def get_extra_examine_tooltips(self):
		return [self.GreenMushboom(), self.spell_upgrades[0], self.spell_upgrades[1], self.GreyMushboom(),
					self.spell_upgrades[2], self.RedMushboom(),
					self.spell_upgrades[3], self.GlassMushboom()]


