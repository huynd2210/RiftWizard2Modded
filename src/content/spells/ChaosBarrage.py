from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class ChaosBarrage(Spell):

	def on_init(self):
		self.name = "Chaos Barrage"
		self.range = 7
		self.damage = 6
		self.num_targets = 9
		self.angle = math.pi / 6
		self.max_charges = 8
		self.tags = [Tags.Chaos, Tags.Sorcery]
		self.can_target_self = False

		self.level = 2

		self.upgrades['num_targets'] = (6, 4, "Mega Barrage")
		self.upgrades['shockwaves'] = (1, 3, "Shockwaves", "Each bolt also deals damage to adjacent enemies")
		self.upgrades['smart_targeting'] = (1, 3, "Smart Bolts", "Chaos barrage ignores allies, and always uses the damage type the target resists the least")

	def get_description(self):
		return ("Fire [{num_targets}_bolts:num_targets] of chaotic energy at random units in a cone.\n"
				"Each bolt randomly deals [{damage}_fire:fire], [{damage}_lightning:lightning], or [{damage}_physical:physical] damage.").format(**self.fmt_dict())

	def get_cone_burst(self, x, y):
		# TODO- this is very generous and frequently goes through walls, fix that
		target = Point(x, y)
		burst = Burst(self.caster.level, self.caster, self.get_stat('range'), expand_diagonals=True, burst_cone_params=BurstConeParams(target, self.angle))
		return [p for stage in burst for p in stage if self.caster.level.can_see(self.caster.x, self.caster.y, p.x, p.y)]

	def _get_possible_targets(self, cone_points):
		possible_targets = [self.caster.level.get_unit_at(p.x, p.y) for p in cone_points]
		possible_targets = [t for t in possible_targets if t and t != self.caster and t.is_alive()]

		if self.get_stat('smart_targeting'):
			possible_targets = [t for t in possible_targets if are_hostile(self.caster, t)]

		if not possible_targets:
			possible_targets = cone_points

		return possible_targets

	def _get_cur_element(self, cur_enemy):
		dtypes = [Tags.Fire, Tags.Lightning, Tags.Physical]
		random.shuffle(dtypes)

		# If there are no points then do a random element even if smart targeting is enabled
		if self.get_stat('smart_targeting') and isinstance(cur_enemy, Unit):
			return min(dtypes, key=lambda t: cur_enemy.resists[t])
		else:
			return dtypes[0]

	def _do_shockwaves(self, target, cur_element):
		for p in self.caster.level.get_adjacent_points(target, filter_walkable=False):
			u = self.caster.level.get_unit_at(*p)
			if u and are_hostile(u, self.caster):
				self.caster.level.deal_damage(p.x, p.y, self.get_stat('damage'), cur_element, self)

	def cast(self, x, y):

		for i in range(self.get_stat('num_targets')):
			cone_points = self.get_cone_burst(x, y)
			possible_targets = self._get_possible_targets(cone_points)

			# If the cone is aimed directly at a wall, dont crash, just abort
			if not possible_targets:
				return

			cur_enemy = random.choice(possible_targets)
			cur_element = self._get_cur_element(cur_enemy)

			start = Point(self.caster.x, self.caster.y)
			target = Point(cur_enemy.x, cur_enemy.y)
			path = Bolt(self.caster.level, start, target)
			for p in path:
				self.caster.level.deal_damage(p.x, p.y, 0, cur_element, self)
				yield

			self.caster.level.deal_damage(target.x, target.y, self.get_stat('damage'), cur_element, self)

			if self.get_stat('shockwaves'):
				yield
				self._do_shockwaves(target, cur_element)


	def get_impacted_tiles(self, x, y):
		return self.get_cone_burst(x, y)


