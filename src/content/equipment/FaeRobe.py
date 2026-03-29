from .common import *

class FaeRobe(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_ROBE
		self.name = "Fae Plate"
		self.description = "Gain 1 SH each turn, up to a maximum of 1"

	def on_advance(self):
		if self.owner.shields < 1:
			self.owner.shields += 1

