from Level import *

from CommonContent import *

import random


class HagSwap(Spell):

	def on_init(self):
		self.name = "Aether Swap"
		self.description = "Swaps places\nOnly targets the Wizard"
		self.range = 12
		self.cool_down = 9

	def can_threaten(self, x, y):
		return distance(self.caster, Point(x, y)) <= self.range and ((not self.requires_los) or self.caster.level.can_see(self.caster.x, self.caster.y, x, y))

	def can_cast(self, x, y):
		unit = self.caster.level.get_unit_at(x, y)
		if not unit:
			return False
		if unit == self.caster:
			return False
		# No interest in swapping wolves and such
		if not unit.is_player_controlled:
			return False
		if not self.caster.level.tiles[x][y].can_walk:
			return False
		return Spell.can_cast(self, x, y)

	def cast(self, x, y):

		target = self.caster.level.get_unit_at(x, y)

		# Do an animation so players see something happening
		for p in self.caster.level.get_points_in_ball(target.x, target.y, 1):
			if p.x == target.x and p.y == target.y:
				continue
			self.caster.level.show_effect(p.x, p.y, Tags.Translocation)

		for p in self.caster.level.get_points_in_ball(x, y, 1):
			if p.x == x and p.y == y:
				continue
			self.caster.level.show_effect(p.x, p.y, Tags.Translocation)

		yield

		path = self.caster.level.get_points_in_line(self.caster, Point(x, y), find_clear=True)
		for i in range(len(path)):
			p1 = path[i]
			p2 = path[-i]
			for p in [p1, p2]:
				self.caster.level.show_effect(p.x, p.y, Tags.Translocation, minor=True)
				yield
				#yield

		self.caster.level.act_move(self.caster, x, y, teleport=True, force_swap=True)

		for p in self.caster.level.get_points_in_ball(target.x, target.y, 1):
			if p.x == target.x and p.y == target.y:
				continue
			self.caster.level.show_effect(p.x, p.y, Tags.Translocation)

		for p in self.caster.level.get_points_in_ball(x, y, 1):
			if p.x == x and p.y == y:
				continue
			self.caster.level.show_effect(p.x, p.y, Tags.Translocation)
