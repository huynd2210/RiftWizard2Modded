from Level import *

from CommonContent import *

import random


class MindMaggotBuff(Buff):

	def on_init(self):
		self.description = "May grow wings"

	def on_advance(self):
		if random.random() > .05:
			return

		self.owner.flying = True
		self.owner.Anim = None # Clear the anim
		self.owner.asset_name = "mind_maggot_winged"
		self.owner.name += " Drone"

		dive = LeapAttack(damage=3, range=4, is_leap=True)
		dive.name = "Dive Attack"
		self.owner.add_spell(dive)
		self.owner.remove_buff(self)
