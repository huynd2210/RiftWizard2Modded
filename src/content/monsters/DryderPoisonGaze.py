from Level import *

from CommonContent import *

import random


class DryderPoisonGaze(Spell):

	def on_init(self):
		self.name = "Toxic Gaze"
		self.description = "Poisons all enemies in line of sight for 3 turns"
		self.cool_down = 10
		self.duration = 3
		self.range = 0

	def get_ai_target(self):
		for u in self.owner.level.get_units_in_los(self.caster):
			if are_hostile(self.owner, u):
				return self.owner

	def cast_instant(self, x, y):
		for u in self.owner.level.get_units_in_los(self.caster):
			if are_hostile(self.owner, u):
				u.apply_buff(Poison(), self.get_stat('duration'))
				for p in self.owner.level.get_points_in_line(self.owner, u)[1:-1]:
					self.owner.level.show_effect(p.x, p.y, Tags.Poison, minor=True)
