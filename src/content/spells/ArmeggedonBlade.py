from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class ArmeggedonBlade(Spell):

	def on_init(self):
		self.name = "Armageddon Blade"
		self.tags = [Tags.Chaos, Tags.Metallic, Tags.Enchantment]
		self.level = 4
		self.max_charges = 6

		self.can_target_empty = False

		# Armor of Armeggedon upgrade to give resists?
		armor_upgrade_text = "Grants 25 resist to [fire:fire], [lightning:lightning], and [physical:physical] damage and provides thorns buff that deals 2 damage for each chaos type to enemies that attack buffed units."
		self.upgrades['armor'] = (1, 2, "Armor of Armageddon", armor_upgrade_text)
		self.upgrades['connected_group'] = (1, 5, "Mass Armaments", "Cast on a connected group of allies.")
		self.upgrades['mega'] = (1, 8, "Mega Armageddon", "Provides unit with a melee version of Mega Annihilate instead of Annihilate.")

	def get_description(self):
		return ("Grants target ally a melee version of Annihilate, gaining any bonuses you have to that spell.")

	def cast_instant(self, x, y):

		units = [self.owner.level.get_unit_at(x, y)]
		if self.get_stat('connected_group'):
			units = self.caster.level.get_connected_group_from_point(x, y, check_friendly=self.caster)
		for unit in units:
			if unit and unit is not self.caster and not are_hostile(unit, self.caster):
				blade = AnnihilateSpell()
				if self.get_stat('mega'):
					blade = MegaAnnihilateSpell()
				blade.statholder = self.owner
				blade.melee = True
				blade.range = 1
				blade.max_charges = 0
				unit.add_spell(blade, prepend=True)
				
				if self.get_stat('armor'):
					buff = ArmageddonArmorBuff(self)
					unit.apply_buff(buff)
				
				self.owner.level.show_effect(unit.x, unit.y, Tags.ArmageddonBlade, speed=2)

from .AnnihilateSpell import AnnihilateSpell
from .ArmageddonArmorBuff import ArmageddonArmorBuff
from .MegaAnnihilateSpell import MegaAnnihilateSpell

