from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class SummonFireDrakeSpell(Spell):

	def on_init(self):
		self.name = "Fire Drake"
		self.range = 4
		self.max_charges = 2
		self.tags = [Tags.Fire, Tags.Conjuration, Tags.Dragon]
		self.level = 4

		self.minion_health = 45
		self.minion_damage = 8
		self.breath_damage = FireDrake().spells[0].damage
		self.minion_range = 7

		self.upgrades['broodlings'] = (1, 5, "Broodlings", "Summoned Fire Drakes can summon 2 Fire Lizards on a 9 turn cooldown.")
		self.upgrades['metal'] = (1, 3, "Metal Dragon", "Summoned Fire Drakes are metallic")
		self.upgrades['dragon_mage'] = (1, 5, "Dragon Mage", "Summoned Fire Drakes can cast your Blazerip with a 4 turn cooldown.\n")

		self.must_target_empty = True

	def make_lizard(self):
		lizard = FireLizard()
		apply_minion_bonuses(self, lizard)
		return lizard

	def cast_instant(self, x, y):
		drake = FireDrake()
		drake.team = self.caster.team
		drake.max_hp = self.get_stat('minion_health')
		drake.spells[0].damage = self.get_stat('breath_damage')
		drake.spells[0].range = self.get_stat('minion_range')
		drake.spells[1].damage = self.get_stat('minion_damage')

		if self.get_stat('dragon_mage'):
			dragon_spell = Blazerip()
			dragon_spell.statholder = self.caster
			dragon_spell.max_charges = 0
			dragon_spell.cur_charges = 0
			dragon_spell.cool_down = 4
			drake.spells.insert(1, dragon_spell)

		if self.get_stat('metal'):
			BossSpawns.apply_modifier(BossSpawns.Metallic, drake)

		if self.get_stat('broodlings'):
			summon = SimpleSummon(self.make_lizard, num_summons=2, cool_down=8)
			drake.spells.insert(0, summon)

		self.summon(drake, Point(x, y))

	def get_description(self):
		return ("Summon a Fire Drake at target square.\n"
				"Fire Drakes have [{minion_health}_HP:minion_health], fly, and have [100_fire:fire] resist.\n"
				"Fire Drakes have a breath weapon which deals [{breath_damage}_fire:fire] damage.\n"
				"Fire Drakes have a melee attack which deals [{minion_damage}_physical:physical] damage.").format(**self.fmt_dict())

	def get_extra_examine_tooltips(self):
		return [FireDrake(), self.spell_upgrades[0], self.make_lizard(), self.spell_upgrades[1], BossSpawns.apply_modifier(BossSpawns.Metallic, FireDrake()), self.spell_upgrades[2]]

from .Blazerip import Blazerip

