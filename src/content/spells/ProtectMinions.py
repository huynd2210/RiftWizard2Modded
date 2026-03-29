from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class ProtectMinions(Spell):

	def on_init(self):
		self.name = "Ironize"
		self.resist = 50
		self.stats.append('resist')
		self.duration = 10
		self.max_charges = 5
		self.level = 3
		
		self.tags = [Tags.Enchantment, Tags.Conjuration, Tags.Metallic]
		self.range = 0

		self.resist_arcane = 0
		self.upgrades['armor_plating'] = (1, 1, "Armor Plating", "Grants 1 SH to all minions.")
		self.upgrades['permanence'] = (1, 2, "Permanent Transmutation", "Permanent duration.")
		self.upgrades['resist_arcane'] = (1, 2, "Arcane Insulation")

	def cast_instant(self, x, y):
		for unit in self.caster.level.units:
			if unit == self.caster:
				continue
			if self.caster.level.are_hostile(unit, self.caster):
				continue
			if not self.get_stat('permanence'):
				unit.apply_buff(IronSkinBuff(self), self.get_stat('duration'))
			else:
				unit.apply_buff(IronSkinBuff(self))
			if self.get_stat('armor_plating'):
				unit.add_shields(1)
			unit.deal_damage(0, Tags.Physical, self)

	def get_description(self):
		return ("All allied units gain [{resist}_physical:physical] resist, [{resist}_fire:fire] resist, and [{resist}_lightning:lightning] resist and become metallic.\n"
				"Lasts [{duration}_turns:duration].").format(**self.fmt_dict())

from .IronSkinBuff import IronSkinBuff

