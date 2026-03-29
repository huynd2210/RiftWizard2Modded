from .common import *

class AmberCube(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_AMULET
		self.name = "Amber Cube"
		self.tag_bonuses[Tags.Nature]['minion_health'] = 10

