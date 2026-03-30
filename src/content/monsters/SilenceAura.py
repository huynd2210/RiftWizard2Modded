from Level import *

from CommonContent import *

import random


class SilenceAura(DamageAuraBuff):
 
	def __init__(self):
		DamageAuraBuff.__init__(self, damage=0, damage_type=Tags.Dark, radius=5)
		self.description = "Each turn, apply Silence for 2 turns to all enemies within a 3 tile radius"

	def on_hit(self, unit):
		unit.apply_buff(Silence(), 2)
