from Level import *

from CommonContent import *

import random


class RavenBlind(Spell):

	def on_init(self):
		self.name = "Mass Blindness"
		self.description = "Blind all enemies for 3 turns"
		self.cool_down = 12
		self.range = 0

	def cast(self, x, y):
		tiles = [t for t in self.caster.level.iter_tiles()]
		random.shuffle(tiles)
		tiles.sort(key=lambda u: distance(self.caster, u))

		for t in tiles:

			u = t.unit
			if u and are_hostile(self.caster, u):
				u.apply_buff(BlindBuff(), 3)

			elif random.random() < .25:
				self.caster.level.deal_damage(t.x, t.y, 0, Tags.Dark, self)

			if random.random() < .05:
				yield
