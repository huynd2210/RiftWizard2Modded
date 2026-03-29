from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class AnnihilateSpell(Spell):

	def on_init(self):
		self.range = 6
		self.name = "Annihilate"
		self.max_charges = 10
		self.damage = 16
		self.tags = [Tags.Chaos, Tags.Sorcery]
		self.level = 2
		self.cascade_range = 0  # Should be cascade range
		self.arcane = 0
		self.dark = 0

		self.upgrades['cascade_range'] =  (3, 3, 'Cascade', 'Hits from Annihilate will jump to nearby targets if the main target is killed')
		self.upgrades['extra'] =  (1, 2, 'Comprehensive Annihilation', 'Annihilate deals additional dark and arcane damage hits')
		self.upgrades['doom_storm'] =  (1, 3, 'Doom Storm', 'Annihilate chains to up to [5:num_targets] units standing in storms in line of sight')

		self.origin_point = None

	def get_description(self):
		desc = "Deals [{damage}_fire:fire] damage, [{damage}_lightning:lightning] damage,"
		desc += " and [{damage}_physical:physical] damage to the target."
		return desc.format(**self.fmt_dict())

	def _get_dtypes(self):
		dtypes = [Tags.Fire, Tags.Lightning, Tags.Physical]
		if self.get_stat('extra'):
			dtypes.extend([Tags.Arcane, Tags.Dark])
		if self.get_stat('crystal'):
			dtypes.extend([Tags.Ice, Tags.Holy])
		return dtypes

	def _get_targets(self, x, y):
		targets = [Point(x, y)]
		if self.get_stat('doom_storm'):
			potential_targets = list(self.owner.level.get_units_in_los(Point(x, y)))

			def is_storm(t):
				storm_types = [BlizzardCloud, StormCloud, RainCloud]
				return self.owner.level.tiles[t.x][t.y].cloud and type(self.owner.level.tiles[t.x][t.y].cloud) in storm_types

			potential_targets = [t for t in potential_targets if is_storm(t)]
			random.shuffle(potential_targets)
			targets.extend(potential_targets[:self.get_stat('num_targets', base=3)])
		return targets

	def _cascade_target(self, cur_target):
		if self.get_stat('cascade_range') and not self.caster.level.get_unit_at(cur_target.x, cur_target.y):
			other_targets = self.caster.level.get_units_in_ball(cur_target, self.get_stat('cascade_range'))
			other_targets = [t for t in other_targets if self.caster.level.are_hostile(t, self.caster)]
			if other_targets:
				new_target = random.choice(other_targets)
				for p in self.owner.level.get_points_in_line(cur_target, new_target)[1:-1]:
					self.owner.level.show_effect(p.x, p.y, Tags.Chaos, minor=True)
				return random.choice(other_targets)
		return cur_target

	def cast(self, x, y):

		for p in self.owner.level.get_points_in_line(self.origin_point or self.caster, Point(x, y))[1:-1]:
			self.owner.level.show_effect(p.x, p.y, Tags.Chaos, minor=True)

		dtypes = self._get_dtypes()
		targets = self._get_targets(x, y)

		for cur_target in targets:
			for dtype in dtypes:
				cur_target = self._cascade_target(cur_target)

				self.caster.level.deal_damage(cur_target.x, cur_target.y, self.get_stat('damage'), dtype, self)
				for i in range(2):
					yield


