from .common import *

class ElvenChainmail(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_ROBE
		self.name = "Elven Chainmail"
		self.resists[Tags.Physical] = 50
		self.resists[Tags.Arcane] = 50
		self.resists[Tags.Lightning] = 50


