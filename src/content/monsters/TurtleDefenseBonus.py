from Level import *

from CommonContent import *

import random


class TurtleDefenseBonus(Stun):

	def on_init(self):
		Stun.on_init(self)
		self.resists[Tags.Physical] = 50
		self.resists[Tags.Fire] = 50
		self.resists[Tags.Lightning] = 50
		self.color = Color(0, 255, 0)
		self.name = "Inside Shell"
