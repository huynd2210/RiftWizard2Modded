from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class PyrostaticHexSpell(Spell):

	def on_init(self):
		self.name = "Pyrostatic Curse"

		self.tags = [Tags.Fire, Tags.Lightning, Tags.Enchantment]
		self.level = 4
		self.max_charges = 10

		self.radius = 5
		self.range = 9
		self.duration = 4

		self.num_targets = 2

		self.upgrades['remove_resistance'] = (1, 2, "Resistance Melting", "Removes 25 Fire resist from targets.")
		self.add_upgrade(ChaosCast())
		self.upgrades['beam'] = (1, 5, "Linear Conductance", "Redealt lightning damage is dealt along a beam instead of just to one target.")

	def get_description(self):
		return ("Curses targets in a [{radius}_tile:radius] radius for [{duration}_turns:duration].\n"
				"Whenever a cursed target takes fire damage, [{num_targets}:num_targets] random enemy units in line of sight of that unit are dealt that much [lightning] damage.\n").format(**self.fmt_dict())

	def cast_instant(self, x, y):
		for p in self.owner.level.get_points_in_ball(x, y, self.get_stat('radius')):
			u = self.owner.level.get_unit_at(p.x, p.y)
			if u and are_hostile(u, self.caster):
				u.apply_buff(PyroStaticHexBuff(self), self.get_stat('duration'))

from .ChaosCast import ChaosCast
from .PyroStaticHexBuff import PyroStaticHexBuff

