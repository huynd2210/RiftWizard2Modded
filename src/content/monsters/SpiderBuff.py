from Level import *

from CommonContent import *

import random


class SpiderBuff(Buff):

	def on_advance(self):

		# Do not make webs if there are no enemy units
		if not any(are_hostile(u, self.owner) for u in self.owner.level.units):
			return
		spawn_webs(self.owner)

	def get_tooltip(self):
		return "Weaves webs each turn"
