from Level import *

from CommonContent import *

import random


class Breath():
	# A sequencing tool for breath weapons and other gaseous blasts
	def __init__(self, level, target, origin, size):
		self.level = level
		assert(isinstance(level, Level))
		assert(isinstance(target, Point))
		assert(isinstance(origin, Point))
		self.target = target
		self.origin = origin
		self.size = size

	def __iter__(self):
		#yield self.origin
		visited = {self.origin}

		for _ in range(self.size):
			candidates = self._get_expansion_candidates(visited)

			# Cut out anything behind the self.caster
			candidates = [c for c in candidates if abs(get_min_angle(self.origin.x, self.origin.y, self.target.x, self.target.y, c.x, c.y)) < (math.pi / 2.0)]

			if not candidates:
				return

			# Rank them by angle from target
			best_candidate = min(candidates, key=lambda x, y: abs(get_min_angle(self.origin.x, self.origin.y, self.target.x, self.target.y, x, y)))

			yield best_candidate
			visited.add(best_candidate)

	def _get_expansion_candidates(self, visited):
		candidates = []
		for previous in visited:
			for adj in self.level.get_points_in_ball(previous.x, previous.y, 1.5):
				if adj in visited:
					continue
				if not self.level.can_walk(adj.x, adj.y):
					continue
				candidates.append(adj)
		return candidates
