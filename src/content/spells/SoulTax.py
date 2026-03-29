from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class SoulTax(Spell):

	def on_init(self):

		self.name = "Soul Tax"

		self.level = 5
		self.range = 4

		self.tags = [Tags.Sorcery, Tags.Dark, Tags.Holy]
		self.max_charges = 4
		self.arcane = 0

		self.upgrades['arcane'] = (1, 2, "Arcane Taxation", "Soul tax deals an additional third of the target's remaining HP as arcane damage.")
		self.upgrades['quick_cast'] = (1, 2, "Insta Tax", "Casting Soul Tax only takes half a turn")
		self.upgrades['target_group'] = (1, 6, "Mass Taxation", "Targets a connected group of enemies.")

	def get_description(self):
		return ("Deal damage to target unit equal to one third of its health as [holy] damage, and then one third of its remaining health as [dark] damage.\n"
				"Heal the caster for the total amount of damage dealt.").format(**self.fmt_dict())		

	def can_cast(self, x, y):
		unit = self.caster.level.get_unit_at(x, y)
		if not unit:
			return False
		if not are_hostile(self.caster, unit):
			return False
		return Spell.can_cast(self, x, y)

	def get_impacted_tiles(self, x, y):
		if not self.get_stat('target_group'):
			return [Point(x, y)]
		else:
			return self.caster.level.get_connected_group_from_point(x, y, check_hostile=self.caster)

	def cast(self, x, y):
		units = [self.caster.level.get_unit_at(x, y)]
		if self.get_stat('target_group'):
			units = self.caster.level.get_connected_group_from_point(x, y, check_hostile=self.caster)
		for unit in units:
			if not unit:
				break
			dtypes = [Tags.Holy, Tags.Dark]
			if self.get_stat('arcane'):
				dtypes.append(Tags.Arcane)
			for dtype in dtypes:
				damage = unit.cur_hp // 3
				dealt = unit.deal_damage(damage, dtype, self)
				self.caster.deal_damage(-dealt, Tags.Heal, self)
				for i in range(4):
					yield
					
				# if the units dead, stop
				if not unit.is_alive():
					break
		yield


