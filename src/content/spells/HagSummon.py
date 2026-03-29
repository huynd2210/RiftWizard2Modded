from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class HagSummon(Spell):

	def on_init(self):

		self.name = "Night Hag"
		self.level = 5
		self.hp_cost = 30
		self.max_charges = 3
		self.requires_los = False
		self.range = 5
		self.tags = [Tags.Blood, Tags.Dark, Tags.Conjuration]

		# Todo- drain not getting minion dmg bonus

		self.upgrades["bone_spear"] = (1, 5, "Spear Hag", "The Night Hag gains your Bone Spear spell on a 4 turn cooldown")
		self.upgrades["nightmare"] = (1, 4, "Nightmare Hag", "The Night hag can cast your Nightmare Aura spell")
		self.upgrades["bone_lady"] = (1, 6, "Bone Queen", "The Night Hag gains the ability to summon small bone shamblers")

	def bone_shambler(self):
		shambler = BoneShambler(8)
		apply_minion_bonuses(self, shambler)
		return shambler

	def hag(self):
		hag = NightHag()
		apply_minion_bonuses(self, hag)

		if self.get_stat('bone_spear'):
			grant_minion_spell(Bonespear, hag, self.caster, 4)

		if self.get_stat('nightmare'):
			grant_minion_spell(NightmareSpell, hag, self.caster, 30)

		if self.get_stat('bone_lady'):
			summon = SimpleSummon(self.bone_shambler, cool_down=4, num_summons=2 + self.get_stat('num_summons'))
			hag.spells.insert(0, summon)

		return hag

	def get_description(self):
		return ("Summon a Night Hag.\n"
				"Night Hags can summon ghosts and drain HP from all living units in line of sight when they are wounded.\n")

	def get_extra_examine_tooltips(self):
		return [self.hag()] + self.spell_upgrades

	def cast_instant(self, x, y):
		hag = self.hag()
		apply_minion_bonuses(self, hag)
		self.summon(hag, Point(x, y))

from .Bonespear import Bonespear
from .NightmareSpell import NightmareSpell

