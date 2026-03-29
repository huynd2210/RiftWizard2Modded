from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class GoldSkullSummonSpell(Spell):

	def on_init(self):
		self.name = "Golden Skull"
		self.tags = [Tags.Dark, Tags.Holy, Tags.Metallic, Tags.Conjuration]
		self.level = 5
		self.max_charges = 2

		example = GoldSkull()

		self.minion_damage = example.spells[0].damage
		self.minion_range = example.spells[0].range
		self.minion_health = example.max_hp
		self.heal = example.spells[1].heal

		self.upgrades['ghost_ball'] = (1, 6, "Ghost Caller", "The Golden Skull gains your Ghostball spell with a 6 turn cooldown")
		self.upgrades['wheel'] = (1, 5, "Bone Wheel", "The Golden Skull gains your Wheel of Death spell with a 12 turn cooldown")
		self.upgrades['bloodshift'] = (1, 4, "Blood Skull", "The Golden Skull gians your Bloodshift spell with a 3 turn cooldown")

	def get_extra_examine_tooltips(self):
		return [self.skull()] + self.spell_upgrades

	def skull(self):
		skull = GoldSkull()
		apply_minion_bonuses(self, skull)

		if self.get_stat('ghost_ball'):
			grant_minion_spell(CallSpirits, skull, self.caster, cool_down=6)
		if self.get_stat('wheel'):
			grant_minion_spell(WheelOfFate, skull, self.caster, cool_down=12)
		if self.get_stat('bloodshift'):
			grant_minion_spell(Bloodshift, skull, self.caster, cool_down=3)		

		return skull

	def get_description(self):
		return ("Summons a golden skull.\n"
				"Golden skulls are teleporting, floating, shielded stationary units.\n"
				"Golden skulls have a [holy] beam attack and a single target healing spell.\n").format(**self.fmt_dict())

	def cast_instant(self, x, y):
		skull = self.skull()

		self.summon(skull, target=Point(x, y))

from .Bloodshift import Bloodshift
from .CallSpirits import CallSpirits
from .WheelOfFate import WheelOfFate

