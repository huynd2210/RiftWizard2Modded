from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class SummonIceDrakeSpell(Spell):

	def on_init(self):
		self.name = "Ice Drake"
		self.range = 4
		self.max_charges = 2
		self.tags = [Tags.Ice, Tags.Conjuration, Tags.Dragon]
		self.level = 4
		
		self.minion_range = 7
		self.minion_health = 45
		self.minion_damage = 8
		self.breath_damage = 7
		self.duration = 2


		self.upgrades['dracolich'] = (1, 4, "Dracolich", "Summoned Ice Drakes are Liches and can create a soul jars.")
		self.upgrades['broodlings'] = (1, 5, "Broodlings", "Summoned Ice Drakes can summon 2 Ice Lizards on a 9 turn cooldown.")
		self.upgrades['dragon_mage'] = (1, 5, "Dragon Mage", "Summoned Ice Drakes can cast Death Chill with an 8 turn cooldown.\nThis Death Chill gains all of your upgrades and bonuses.")

		self.must_target_empty = True

	def get_extra_examine_tooltips(self):
		return [IceDrake(), self.spell_upgrades[0], self.spell_upgrades[1], self.make_lizard(), self.spell_upgrades[2]]

	def make_lizard(self):
		lizard = IceLizard()
		apply_minion_bonuses(self, lizard)
		return lizard

	def cast_instant(self, x, y):
		drake = IceDrake()

		drake.max_hp = self.get_stat('minion_health')
		drake.spells[0].damage = self.get_stat('breath_damage')
		drake.spells[0].range = self.get_stat('minion_range')
		drake.spells[0].duration = self.get_stat('duration')
		drake.spells[1].damage = self.get_stat('minion_damage')

		if self.get_stat('dragon_mage'):
			dchill = DeathChill()
			dchill.statholder = self.caster
			dchill.max_charges = 0
			dchill.cur_charges = 0
			dchill.cool_down = 8
			drake.spells.insert(1, dchill)

		if self.get_stat('broodlings'):
			summon = SimpleSummon(self.make_lizard, num_summons=2, cool_down=8)
			drake.spells.insert(0, summon)

		if self.get_stat('dracolich'):
			BossSpawns.apply_modifier(BossSpawns.Lich, drake)

		self.summon(drake, Point(x, y))

	def get_description(self):
		return ("Summon an Ice Drake at target square.\n"		
				"Ice Drakes have [{minion_health}_HP:minion_health], fly, and have [100_ice:ice] resist.\n"
				"Ice Drakes have a breath weapon which deals [{minion_damage}_ice:ice] damage and [freezes] units.\n"
				"Ice Drakes have a melee attack which deals [{minion_damage}_physical:physical] damage.").format(**self.fmt_dict())

from .DeathChill import DeathChill

