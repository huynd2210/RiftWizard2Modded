from Level import *

from CommonContent import *

import random


class WizardSwap(Spell):

	def __init__(self, tag):
		self.tag = tag
		Spell.__init__(self)

	def on_init(self):
		self.name = "%s Swap" % self.tag.name
		self.description = "Swaps places with a random %s unit" % self.tag.name
		self.cool_down = 18

	def can_threaten(self, x, y):
		return False

	def can_swap(self, u):
		if u == self.caster:
			return False
		if not self.caster.flying:
			if not self.caster.level.tiles[u.x][u.y].can_walk:
				return False
		else:
			if not self.caster.level.tiles[u.x][u.y].can_fly:
				return False
		if self.tag not in u.tags:
			return False

		# Do not swap 3x3 monsters
		# Technically maybe possible but tricky so lets not worry about it		
		if u.radius:
			return False

		return True

	def can_cast(self, x, y):
		return any(self.can_swap(u) for u in self.caster.level.units)

	def cast_instant(self, x, y):
		target = random.choice([u for u in self.caster.level.units if self.can_swap(u)])
		
		path = self.caster.level.get_points_in_line(self.caster, target, find_clear=True)
		for i in range(len(path)):
			p1 = path[i]
			p2 = path[-i]
			for p in [p1, p2]:
				self.caster.level.show_effect(p.x, p.y, Tags.Translocation, minor=True)

		self.caster.level.act_move(self.caster, target.x, target.y, teleport=True, force_swap=True)

		self.caster.level.show_effect(target.x, target.y, Tags.Translocation)
		self.caster.level.show_effect(self.caster.x, self.caster.y, Tags.Translocation)
