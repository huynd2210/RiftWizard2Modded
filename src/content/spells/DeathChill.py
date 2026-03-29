from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class DeathChill(Spell):

	def on_init(self):

		self.name = "Death Chill"
		
		self.level = 3
		self.tags = [Tags.Enchantment, Tags.Dark, Tags.Ice]

		self.duration = 5
		self.radius = 3
		self.damage = 11

		self.range = 9

		self.max_charges = 12

		self.can_target_empty = False

		self.upgrades['raise_skeleton'] = (1, 3, "Icy Necromancy", "Raise slain [living] units as Icy Skeletons.")
		self.upgrades['deal_poison'] = (1, 3, "Slaughter Chill", "Also deals poison damage to main target.")
		self.upgrades['mass_deathchill'] = (1, 6, "Mass Death Chill", "Applies Death Chill to a connected group of enemies.")

	def get_impacted_tiles(self, x, y):
		tiles = [Point(x, y)]
		if self.get_stat('mass_deathchill'):
			tiles = self.caster.level.get_connected_group_from_point(x, y, check_hostile=self.caster)
		return tiles

	def get_description(self):
		return ("Deal [{damage}_dark:dark] damage to the target each turn for [{duration}_turns:duration].\n"
				"If the target dies during this time, deals [{damage}_ice:ice] damage and inflicts [frozen] for [{duration}_turns:duration] on all enemies within a [{radius}_tiles:radius] radius.\n"
				+ text.frozen_desc).format(**self.fmt_dict())

	def cast_instant(self, x, y):
		targets = [self.caster.level.get_unit_at(x, y)]
		if self.get_stat('mass_deathchill'):
			targets = self.caster.level.get_connected_group_from_point(x, y, check_hostile=self.caster) #Currently it's going to apply death chill to allies as well, let me know if you want this to change

		for target in targets:
			if target:
				target.apply_buff(DeathChillDebuff(self), self.get_stat('duration'))

from .DeathChillDebuff import DeathChillDebuff

