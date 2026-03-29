from .common import *

class RobeOfVoid(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_ROBE
		self.name = "Robe of Void"

		self.resists[Tags.Arcane] = 75
		self.resists[Tags.Dark] = 50
		self.tag_bonuses_pct[Tags.Arcane]['max_charges'] = 20
		self.tag_bonuses_pct[Tags.Translocation]['max_charges'] = 20

