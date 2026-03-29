from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class EssenceFlux(Spell):

	def on_init(self):
		self.name = "Essence Flux"
		self.tags = [Tags.Arcane, Tags.Chaos, Tags.Enchantment]

		self.max_charges = 12
		self.level = 4
		self.range = 7
		self.radius = 4

		self.upgrades['radius'] = (2, 2)
		self.upgrades['max_charges'] = (6, 2)

	def get_description(self):
		return ("Swap the polarity of the resistances of all other units in a [{radius}_tile:radius] area.\n"
				"[Fire] resistance is swapped with [ice].\n"
				"[Lightning] resistance is swapped with [physical].\n"
				"[Dark] resistance is swapped with [holy].\n"
				"[Poison] resistance is swapped with [arcane].\n").format(**self.fmt_dict())

	def cast(self, x, y):

		points = list(self.caster.level.get_points_in_ball(x, y, self.get_stat('radius')))
		random.shuffle(points)
		for p in points:

			unit = self.caster.level.get_unit_at(p.x, p.y)

			if unit == self.caster:
				continue

			if unit:
				old_resists = unit.resists.copy()
				for e1, e2 in [
					(Tags.Fire, Tags.Ice),
					(Tags.Lightning, Tags.Physical),
					(Tags.Dark, Tags.Holy),
					(Tags.Poison, Tags.Arcane)]:

					if old_resists[e1] == 0 and old_resists[e2] == 0:
						continue

					if old_resists[e1] == old_resists[e2]:
						continue

					unit.resists[e1] = old_resists[e2]
					unit.resists[e2] = old_resists[e1]

					color = e1.color if old_resists[e1] > old_resists[e2] else e2.color
					self.caster.level.show_effect(unit.x, unit.y, Tags.Debuff_Apply, fill_color=color)
			else:
				self.owner.level.show_effect(p.x, p.y, Tags.Chaos)
			if random.random() < .25:
				yield


