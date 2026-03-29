from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class Freeze(Spell):

	def on_init(self):
		self.tags = [Tags.Enchantment, Tags.Ice]
		self.level = 2
		self.name = "Freeze"
	
		self.duration = 5
		
		self.max_charges = 20

		self.range = 8

		self.upgrades['refreezing'] = (1, 4, "Refreezing", "The target is refrozen every turn for the duration.")
		self.upgrades['freeze_group'] = (1, 4, "Mass Freeze", "Freeze a connected group of enemies.")
		self.upgrades['quick_cast'] = (1, 2, "Quickcast", "Casting freeze only takes half a turn")

	def get_impacted_tiles(self, x, y):
		tiles = [Point(x, y)]
		if self.get_stat('freeze_group'):
			tiles = self.caster.level.get_connected_group_from_point(x, y, check_hostile=self.caster)

		return tiles

	def can_cast(self, x, y):
		return self.caster.level.get_unit_at(x, y) and Spell.can_cast(self, x, y)

	def cast(self, x, y):
		targets = [self.caster.level.get_unit_at(x, y)]
		if self.get_stat('freeze_group'):
			targets = self.caster.level.get_connected_group_from_point(x, y, check_hostile=self.caster)

		for target in targets:
			if target:
				target.apply_buff(FrozenBuff(), self.get_stat('duration')-self.get_stat('refreezing')) #subtracting refreezing because that adds a stack due to the logic
				if self.get_stat('refreezing'):
					target.apply_buff(RefreezeBuff(), self.get_stat('duration'))
				self.owner.level.show_beam(self.caster, target, Tags.Ice, minor=True, inclusive=False)
			yield
		yield #2 yields just in case no targets

	def get_description(self):
		return ("Target unit is [frozen] for [{duration}_turns:duration].\n"
			    + text.frozen_desc).format(**self.fmt_dict())

from .RefreezeBuff import RefreezeBuff

