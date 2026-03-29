from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class ImmolateSpell(Spell):

	def on_init(self):
		self.name = "Immolate"
		self.tags = [Tags.Fire, Tags.Enchantment]
		self.level = 2
		self.must_target_empty = False

		self.damage = 3
		self.damage_growth = 3
		self.duration = 8
		self.max_charges = 10

		self.range = 8
		self.radius = 3

		self.stats.append('damage_growth')

		self.upgrades['mass_immolate'] = (1, 3, "Conflagration", "Immolate also affects a connected group of enemies.")
		self.upgrades['radiant_heat'] = (1, 4, "Radiant Heat", "Immolate deals half damage to units in a [3_tile:radius] radius around the target each turn.")
		self.upgrades['dragon_soul'] = (1, 2, "Dragon Soul", "When an immolated enemy dies, regain a charge of a random level 4 or lower [dragon] spell you know.")

		self.can_target_empty = False

	def get_description(self):
		return ("Target enemy takes [{damage}_fire:fire] damage each turn for [{duration}_turns:duration].\n"
				"This damage increases by [{damage_growth}_damage:damage] each turn.").format(**self.fmt_dict())

	def get_impacted_tiles(self, x, y):

		if self.get_stat('mass_immolate'):

			candidates = set([Point(x, y)])
			unit_group = set()

			while candidates:
				candidate = candidates.pop()
				unit = self.caster.level.get_unit_at(candidate.x, candidate.y)
				if unit and unit not in unit_group:

					if not are_hostile(unit, self.caster):
						continue
					if unit == self.caster:
						continue
					unit_group.add(unit)

					for p in self.caster.level.get_adjacent_points(Point(unit.x, unit.y), filter_walkable=False):
						candidates.add(p)

			return unit_group
		else:
			return [Point(x, y)]

	def cast(self, x, y):

		for p in self.owner.level.get_points_in_line(self.owner, Point(x, y))[1:-1]:
			self.owner.level.show_effect(p.x, p.y, Tags.Fire, minor=True)

		if self.get_stat('mass_immolate'):
			for t in self.get_impacted_tiles(x, y):
				u = self.owner.level.get_unit_at(t.x, t.y)
				if u:
					self.owner.level.show_effect(t.x, t.y, Tags.Immolate)
					u.apply_buff(ImmolateBuff(self), self.get_stat('duration'))
					yield

		else:
			u = self.owner.level.get_unit_at(x, y)
			if not u:
				return

			self.owner.level.show_effect(u.x, u.y, Tags.Immolate)
			u.apply_buff(ImmolateBuff(self), self.get_stat('duration'))
			yield

from .ImmolateBuff import ImmolateBuff

