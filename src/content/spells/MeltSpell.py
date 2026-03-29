from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class MeltSpell(Spell):

	def on_init(self):
		self.tags = [Tags.Fire, Tags.Sorcery]
		self.level = 2
		self.max_charges = 15
		self.name = "Melt"
		self.damage = 22
		self.element = Tags.Fire
		self.range = 6
		self.duration = 3

		self.can_target_empty = False

		self.upgrades['mass_melt'] = (1, 3, "Mass Melt", "Chains to up to [4:num_targets] adjacent enemies.")
		self.upgrades['ice_resist'] = (1, 3, "Ice Penetration", "Melt also reduces [ice] resist by 100")
		self.add_upgrade(MeltFlame())

	def get_impacted_tiles(self, x, y):
		targets = []

		if self.get_stat('mass_melt'):
			connected_group = self.caster.level.get_connected_group_from_point(x, y, check_hostile=self.caster, num_targets=self.get_stat('num_targets', base=4) + 1)
			for target in connected_group:
				targets.append(target)
		else:
			unit = self.caster.level.get_unit_at(x, y)
			if unit:
				targets.append(unit)

		return targets

	def cast_instant(self, x, y):

		targets = self.get_impacted_tiles(x, y)

		for target in targets:
			self.caster.level.deal_damage(target.x, target.y, self.get_stat('damage'), self.element, self)
			if target.is_alive():
					target.apply_buff(MeltBuff(self), self.get_stat('duration'))

	def get_description(self):
		return "Target unit takes [{damage}_fire:fire] damage and loses [100_physical:physical] resist.".format(**self.fmt_dict())

from .MeltBuff import MeltBuff
from .MeltFlame import MeltFlame

