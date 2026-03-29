from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class HeavenlyIdolShieldGazeSpell(Spell):

	def on_init(self):
		self.name = "Shield Gaze"
		self.tags = [Tags.Holy]
		self.can_target_self = True

	def get_description(self):
		return ("Set the SH of a unit with less than 4 SH to 4 SH.").format(**self.fmt_dict())

	def cast(self, x, y):
		unit = self.caster.level.get_unit_at(x, y)
		if unit:
			unit.shields = 4
			for p in self.caster.level.get_points_in_line(self.caster, unit):
				self.caster.level.deal_damage(p.x, p.y, 0, Tags.Holy, self)
		yield

	def get_ai_target(self):
		elligible_targets = [u for u in self.caster.level.units if not are_hostile(u, self.caster) and u.shields < 4]
		elligible_targets = [u for u in elligible_targets if u != self.caster]
		if elligible_targets:
			random.shuffle(elligible_targets)
			unit = min(elligible_targets, key=lambda u: u.shields)
			return unit
		else:
			return None


