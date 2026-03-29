from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class FeedingFrenzySpell(Spell):

	def on_init(self):
		self.max_charges = 5
		self.name = "Sight of Blood"
		self.duration = 4
		self.range = 10

		self.hp_cost = 20

		self.demon_units = 0
		self.upgrades['duration'] = (3, 3)
		self.upgrades['demon_units'] = (1, 2, "Demon Frenzy", "Demon units are also affected")
		self.upgrades['requires_los'] = (-1, 2, "Blindcasting", "Sight of Blood can be cast without line of sight")
		
		self.tags = [Tags.Nature, Tags.Blood, Tags.Enchantment]
		self.level = 3

	def can_affect(self, unit):
		if Tags.Living not in unit.tags and not (self.get_stat('demon_units') and Tags.Demon in unit.tags):
			return False
		if unit == self.caster:
			return False
		if not are_hostile(self.caster, unit):
			return False
		return True

	def get_impacted_tiles(self, x, y):
		return [u for u in self.caster.level.get_units_in_los(Point(x, y)) if self.can_affect(u)]

	def cast(self, x, y):

		target = self.caster.level.get_unit_at(x, y)
		if not target:
			return

		self.caster.level.deal_damage(x, y, 0, Tags.Fire, self)
		target.apply_buff(Stun(), self.get_stat('duration'))

		for unit in self.caster.level.get_units_in_los(target):
			if unit == target:
				continue
			if not self.can_affect(unit):
				continue
			unit.apply_buff(BerserkBuff(), self.get_stat('duration'))

		yield

	def can_cast(self, x, y):
		unit = self.caster.level.get_unit_at(x, y)
		if not unit:
			return False
		if not self.can_affect(unit):
			return False
		if unit.cur_hp == unit.max_hp:
			return False
		return Spell.can_cast(self, x, y)

	def get_description(self):
		return ("Must target a damaged [living] unit.\n"
				"The target is [stunned] for [{duration}_turns:duration].\n"
				+ text.stun_desc + '\n'
				+ "All [living] enemies in line of sight of the target go [berserk] for [{duration}_turns:duration].\n"
				+ text.berserk_desc).format(**self.fmt_dict())


