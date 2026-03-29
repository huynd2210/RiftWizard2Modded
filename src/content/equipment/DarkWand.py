from .common import *

class DarkWand(Equipment):

	def on_init(self):
		self.name = "Dark Staff"
		self.slot = ITEM_SLOT_STAFF
		self.asset_name = 'dark_wand'

		self.tag_bonuses[Tags.Dark]['max_charges'] = 1
		self.tag_bonuses_pct[Tags.Dark]['minion_health'] = 50
		self.tag_bonuses_pct[Tags.Dark]['damage'] = 50

