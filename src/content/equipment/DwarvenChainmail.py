from .common import *

class DwarvenChainmail(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_ROBE
		self.name = "Dwarven Chainmail"
		self.resists[Tags.Physical] = 50
		self.resists[Tags.Fire] = 50
		self.resists[Tags.Dark] = 50

