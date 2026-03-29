from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class SummonGiantBear(Spell):

	def on_init(self):
		self.max_charges = 2
		self.name = "Giant Bear"
		self.minion_health = 75
		self.minion_damage = 10
		
		self.tags = [Tags.Nature, Tags.Conjuration]
		self.level = 3

		self.minion_attacks = 2

		self.upgrades['armored'] = (1, 3, "Metal Bear", "Summons a metallic bear instead of a giant bear.", "species")
		self.upgrades['venom'] = (1, 3, "Venom Bear", "Summons a venom bear instead of a giant bear.  Venom Bears have a poison bite, and heal whenever an enemy takes poison damage.", "species")
		self.upgrades['blood'] = (1, 3, "Blood Bear", "Summons a blood bear instead of a giant bear.  Blood bears are resistant to dark damage, and deal increasing damage with each attack.", "species")

		self.must_target_walkable = True
		self.must_target_empty = True

	def get_extra_examine_tooltips(self):
		return [self.bear(), self.spell_upgrades[0], self.armored_bear(), self.spell_upgrades[1], self.venom_bear(), self.spell_upgrades[2], self.blood_bear()]

	def bear(self):

		bear = Unit()
		bear.max_hp = self.get_stat('minion_health')
		
		bear.name = "Giant Bear"
		bear.asset_name = "giant_bear"
		bear.spells.append(SimpleMeleeAttack(self.get_stat('minion_damage')))

		bear.tags = [Tags.Living, Tags.Nature]

		bear.spells[0].attacks = self.get_stat('minion_attacks')
		if self.get_stat('minion_attacks') > 1:
			bear.spells[0].description += "\nAttacks %d times." % self.get_stat('minion_attacks')
		
		return bear

	def venom_bear(self):
		bear = self.bear()
		bear.name = "Venom Beast"
		bear.asset_name = "giant_bear_venom"
		bear.resists[Tags.Poison] = 100
		bear.tags = [Tags.Living, Tags.Poison, Tags.Nature]

		bite = SimpleMeleeAttack(damage=self.get_stat('minion_damage'), buff=Poison, buff_duration=5)
		bite.name = "Poison Bite"
		bear.spells = [bite]

		bear.buffs = [VenomBeastHealing()]
		return bear

	def armored_bear(self):
		bear = BossSpawns.Metallic(self.bear())
		bear.max_hp = self.get_stat('minion_health')
		return bear

	def blood_bear(self):
		bear = BloodBear()

		bear.spells[0].attacks = self.get_stat('minion_attacks')
		bear.spells[0].description += "\nAttacks %d times." % self.get_stat('minion_attacks')

		apply_minion_bonuses(self, bear)
		return bear

	def cast(self, x, y):

		if self.get_stat('venom'):
			bear = self.venom_bear()

		elif self.get_stat('armored'):
			bear = self.armored_bear()

		elif self.get_stat('blood'):
			bear = self.blood_bear()

		else:
			bear = self.bear()

		self.summon(bear, Point(x, y))
		yield

	def get_description(self):
		return ("Summon a giant bear.\n"
				"The bear has [{minion_health}_HP:minion_health].\n"
				"The bear has a melee attack which deals [{minion_damage}_physical:physical] damage.").format(**self.fmt_dict())

from .VenomBeastHealing import VenomBeastHealing

