from Level import *

from CommonContent import *

import random


class BansheeFearAura(DamageAuraBuff):

	def __init__(self):
		DamageAuraBuff.__init__(self, damage=0, damage_type=Tags.Dark, radius=5)
		self.description = "Each turn, apply Fear for 1 turn to all enemies within a 5 tile radius"

	def on_hit(self, unit):
		unit.apply_buff(FearBuff(), 1)
