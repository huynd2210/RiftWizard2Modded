from .common import *

class TranslocationBoots(Equipment):

	def on_init(self):

		self.slot = ITEM_SLOT_BOOTS
		self.name = "Translocation Boots"
		self.tag_bonuses_pct[Tags.Translocation]['max_charges'] = 25
		self.tag_bonuses[Tags.Translocation]['range'] = 2

