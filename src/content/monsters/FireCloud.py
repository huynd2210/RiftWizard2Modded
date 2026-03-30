from Level import *

from CommonContent import *

import random


class FireCloud(Cloud):

	def __init__(self):
		Cloud.__init__(self)
		self.duration = 3
		self.damage = 5
		self.color = Color(230, 0, 0)

	def on_advance(self):
		self.level.deal_damage(self.x, self.y, self.damage, Tags.Fire, self)
