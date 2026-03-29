from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class ScourgeSpell(Spell):

	def on_init(self):
		self.name = "Scourge"
		self.level = 2
		self.max_charges = 9
		self.tags = [Tags.Holy, Tags.Enchantment]
		self.damage = 5
		self.duration = 5
		self.radius = 1

		self.upgrades['refresh_conjuration'] = (1, 3, "Redemption", "When a Scourged enemy dies, gain a charge of a random Holy conjuration.")
		self.upgrades['refresh_dominate'] = (1, 3, "Conversion", "When a Scourged enemy dies, gain a charge of Dominate.")
		self.upgrades['mass_scourge'] = (1, 4, "Mass Scourge", "Scourge is applied to a connected group of enemies.")

		self.range = 6

		self.can_target_empty = False

	def get_impacted_tiles(self, x, y):
		tiles = [Point(x, y)]
		if self.get_stat('mass_scourge'):
			tiles = self.caster.level.get_connected_group_from_point(x, y, check_hostile=self.caster)
		return tiles

	def get_description(self):
		return ("The target is stunned for [{duration}_turns:duration].\n"
				"Each turn, the target and all units within [{radius}_tiles:radius] take [{damage}_holy:holy] damage.").format(**self.fmt_dict())

	def cast_instant(self, x, y):
		targets = [self.caster.level.get_unit_at(x, y)]
		if self.get_stat('mass_scourge'):
			targets = self.caster.level.get_connected_group_from_point(x, y, check_hostile=self.caster) #Currently it's going to scourge allies as well, let me know if you want this to change

		for target in targets:
			if target:
				target.apply_buff(ScourgeBuff(self), self.get_stat('duration'))

from .Dominate import Dominate
from .ScourgeBuff import ScourgeBuff

