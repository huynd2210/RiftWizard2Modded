from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class ArcLightning(Spell):

	def on_init(self):
		self.name = "Arc Lightning"
		self.tags = [Tags.Lightning, Tags.Sorcery]
		self.max_charges = 1
		self.level = 6
		self.num_targets = 4
		self.friendly_fire = 1

		self.damage = 32
		self.element = Tags.Lightning
		self.range = 18

		self.upgrades['arcane_arcs'] = (1, 5, "Proton Storm", "Arc Lightning deals [4_arcane:arcane] damage to all units in line of sight of each arc target")
		self.upgrades['enervation'] = (1, 4, "Enervation", "Arc Lightning heals allies instead of damaging them")
		self.upgrades['num_targets'] = (4, 5, "Multi Flash")

	def get_description(self):
		return ("Lightning arcs to [{num_targets}_enemies:num_targets] visible from the target tile.\n"
				"Each arc deals [{damage}_lightning:lightning] damage to units in a beam.\n"
				"Then, this process repeats once for half damage at each targeted enemy.").format(**self.fmt_dict())

	def cast(self, x, y, is_echo=False):
		center_unit = self.caster.level.get_unit_at(x, y)

		if not center_unit or self.friendly_fire or self.caster.level.are_hostile(center_unit, self.caster):
			self.caster.level.deal_damage(x, y, self.get_stat('damage'), self.element, self)
			yield 1

		targets = set(t for t in self.caster.level.get_units_in_los(Point(x, y)) if self.caster.level.are_hostile(t, self.caster))
		chosen_targets = []
		for i in range(self.get_stat('num_targets')):
			if not targets:
				break

			target = targets.pop()
			chosen_targets.append(target)

			if self.get_stat('arcane_arcs'):
				for u in self.owner.level.get_units_in_los(target):
					u.deal_damage(self.get_stat('damage', base=4), Tags.Arcane, self)
				yield 1

			for p in self.caster.level.get_points_in_line(Point(x, y), target, find_clear=True)[1:]:

				damage = self.get_stat('damage')
				if is_echo:
					damage //= 2

				unit = self.caster.level.get_unit_at(p.x, p.y)

				if self.get_stat('enervation') and unit and not self.caster.level.are_hostile(unit, self.caster):
					unit.heal(damage, self)
				else:
					self.caster.level.deal_damage(p.x, p.y, damage, self.element, self)
			
			yield 1

		if not is_echo:
			recursions = [self.cast(t.x, t.y, is_echo=True) for t in chosen_targets]
			while recursions:
				recursions = [r for r in recursions if next(r)]
				yield 1

		yield 0


