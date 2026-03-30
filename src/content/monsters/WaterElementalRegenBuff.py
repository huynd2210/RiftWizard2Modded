from Level import *

from CommonContent import *

import random


class WaterElementalRegenBuff(Buff):

	def on_init(self):
		self.color = Tags.Nature.color
		self.description = "Regenerates 15 hp per turn while soaked, otherwise dies"

	def on_advance(self):
		if self.owner.has_buff(SoakedBuff):
			self.owner.heal(15, self)
		else:
			self.owner.kill()
