from .common import *

class RobeOfTheDruid(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_ROBE
		self.name = "Robe of the Druids"
		self.resists[Tags.Poison] = 100
		self.tag_bonuses[Tags.Nature]['max_charges'] = 2

