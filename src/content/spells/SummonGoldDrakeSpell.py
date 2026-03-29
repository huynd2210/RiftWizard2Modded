from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class SummonGoldDrakeSpell(Spell):

	def on_init(self):
		self.name = "Gold Drake"
		self.range = 4
		self.max_charges = 2
		self.tags = [Tags.Holy, Tags.Conjuration, Tags.Dragon]
		self.level = 6

		self.minion_health = 45
		self.minion_damage = 8
		self.breath_damage = 9
		self.minion_range = 7
		self.shields = 0

		self.upgrades['dragon_saint'] = (1, 3, "Dragon Saint", "Deals 14 [holy_damage:holy] to anything that deals damage to the Gold Drake.")
		self.upgrades['immortal_dragon'] = (1, 3, "Immortal Dragon", "Gold Drake gains the Immortal modifier.")
		self.upgrades['dragon_mage'] = (1, 4, "Dragon Mage", "Summoned Gold Drakes can cast Healing Light with a 8 turn cooldown.\nThis Healing Light gains all of your upgrades and bonuses.")
		#self.add_upgrade(GoldGuardian())

		self.must_target_empty = True

	def cast_instant(self, x, y):
		drake = GoldDrake()
		drake.team = self.caster.team
		drake.max_hp = self.get_stat('minion_health')
		drake.spells[0].damage = self.get_stat('breath_damage')
		drake.spells[0].range = self.get_stat('minion_range')
		drake.spells[1].damage = self.get_stat('minion_damage')
		drake.shields += self.get_stat('shields')
		
		if self.get_stat('dragon_mage'):
			hlight = HealMinionsSpell()
			hlight.statholder = self.caster
			hlight.max_charges = 0
			hlight.cur_charges = 0
			hlight.cool_down = 8
			drake.spells.insert(1, hlight)

		if self.get_stat('dragon_saint'):
			drake.apply_buff(DragonSaintThornsBuff(self))

		if self.get_stat('immortal_dragon'):
			BossSpawns.apply_modifier(BossSpawns.Immortal, drake)

		self.summon(drake, Point(x, y))

	def get_description(self):
		return ("Summon a Gold Drake.\n"
				"Gold drakes have [{minion_health}_HP:minion_health], [100_holy:holy] resist, and can fly.\n"
				"Gold drakes have a breath weapon which deals [{breath_damage}_holy:holy] damage to enemies and heals allies for [{breath_damage}_HP:heal].\n"
				"Gold drakes have a melee attack which deals [{minion_damage}_physical:physical] damage").format(**self.fmt_dict())

	def get_extra_examine_tooltips(self):
		return [GoldDrake()] + self.spell_upgrades

from .DragonSaintThornsBuff import DragonSaintThornsBuff
from .GoldGuardian import GoldGuardian
from .HealMinionsSpell import HealMinionsSpell

