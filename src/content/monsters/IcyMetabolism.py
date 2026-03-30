from Level import *

from CommonContent import *

import random


class IcyMetabolism(Buff):

	def on_init(self):
		self.name = "Icy Metabolism"
		self.color = Tags.Ice.color
		self.heal = 10

	def get_tooltip(self):
		return "Heals %d HP per turn while frozen" % self.heal 

	def on_advance(self):
		if self.owner.has_buff(FrozenBuff):
			self.owner.deal_damage(-self.heal, Tags.Heal, self)
