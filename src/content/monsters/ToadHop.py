from Level import *

from CommonContent import *

import random


class ToadHop(Spell):

	def on_init(self):
		self.name = "Frog Hop"
		self.description = "Hops to a random tile up to 4 tiles away"
		self.range = 0
		self.cool_down = 4

	def cast_instant(self, x, y):
		randomly_teleport(self.caster, 4, flash=True, requires_los=True)
