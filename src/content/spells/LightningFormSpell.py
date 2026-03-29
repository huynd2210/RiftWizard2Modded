from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class LightningFormSpell(Spell):

	def on_init(self):
		self.range = 0
		self.max_charges = 3
		self.name = "Lightning Form"
		self.physical_resistance = 0
		
		self.tags = [Tags.Lightning, Tags.Enchantment]
		self.level = 4

		self.upgrades['lingering_form'] = (1, 2, "Lingering Form", "Lasts 3 turns after you cast a [lightning:lightning] spell instead of vanishing instantly.")
		self.upgrades['fire_form'] = (1, 3, "Fire Form", "Also works on [fire:fire] spells and gives [100_fire:fire] resist.")
		self.upgrades['crackling_aura'] = (1, 4, "Crackling Aura", "In lightning form, deal [5_lightning:lightning] damage to up to [4:num_targets] enemies in a 5 tile radius each turn.")

	def cast(self, x, y):
		self.caster.apply_buff(LightningFormBuff(self))
		yield

	def get_description(self):
		return ("Whenever you cast a [lightning] spell, teleport to that spell's target.\n"
				"Gain [100_lightning:lightning] resistance.\n"
				"Gain [100_physical:physical] resistance.\n"
				"This effect ends the first turn that you fail to cast a [lightning] spell.").format(**self.fmt_dict())

from .LightningFormBuff import LightningFormBuff

