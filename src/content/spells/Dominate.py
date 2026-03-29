from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class Dominate(Spell):

	def on_init(self):
		self.name = "Dominate"
		self.range = 5
		self.max_charges = 4
	
		self.tags = [Tags.Arcane, Tags.Enchantment]
		self.level = 3

		self.hp_threshold = 40
		self.check_cur_hp = 0

		self.upgrades['hp_threshold'] = (40, 3, 'HP Threshold', 'Increase the maximum HP units which can be targeted')
		self.upgrades['check_cur_hp'] = (1, 4, 'Brute Force', 'Dominate targets based on current hp instead of maximum hp.')
		self.upgrades['make_lich'] = (1, 4, "Undead Servitude", "Transforms the target into a lich.")

	def can_cast(self, x, y):
		if not Spell.can_cast(self, x, y):
			return False
		unit = self.caster.level.get_unit_at(x, y)
		if unit is None:
			return False
		if not are_hostile(unit, self.caster):
			return False
		hp = unit.cur_hp if self.get_stat('check_cur_hp') else unit.max_hp
		return hp <= self.get_stat('hp_threshold')

	def cast(self, x, y):
		unit = self.caster.level.get_unit_at(x, y)
		if self.get_stat('make_lich'):
			BossSpawns.apply_modifier(BossSpawns.Lich, unit)
		unit.team = self.caster.team
		yield

	def get_description(self):
		return ("Target enemy unit with no more than [{hp_threshold}_max_HP:heal] becomes your minion.").format(**self.fmt_dict())


