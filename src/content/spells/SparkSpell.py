from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class SparkSpell(Spell):

	def on_init(self):
		self.name = "Spark"
		self.description = "Deal lightning damage to the target.  Chains to a limited number of nearby targets."
		self.range = 8
		self.max_charges = 26
		self.level = 1
		self.tags = [Tags.Lightning, Tags.Sorcery]
		self.damage = 6

		self.num_targets = 3
		self.cascade_range = 3
		self.upgrades['num_targets'] = (2, 2)
		self.upgrades['damage'] = (6, 2)

	def cast(self, x, y):
		prev = self.caster
		target = Point(x, y)
		targets_left = self.get_stat('num_targets')

		while targets_left > 0 and target:
			targets_left -= 1
			for p in self.caster.level.get_points_in_line(prev, target)[1:]:
				self.caster.level.show_effect(p.x, p.y, Tags.Lightning)
				yield

			self.caster.level.deal_damage(target.x, target.y, self.get_stat('damage'), Tags.Lightning, self)
			yield

			possible_targets = self.caster.level.get_units_in_ball(target, self.get_stat('cascade_range'))

			target_unit = self.caster.level.get_unit_at(target.x, target.y)
			if target_unit in possible_targets:
				possible_targets.remove(target_unit)
			if self.get_stat('no_friendly_fire'):
				possible_targets = [t for t in possible_targets if are_hostile(self.caster, t)]
			if not self.get_stat('wall_pen'):
				possible_targets = [t for t in possible_targets if self.caster.level.can_see(t.x, t.y, target.x, target.y)]

			prev = target
			if possible_targets:
				target = random.choice(possible_targets)
			else:
				target = None


