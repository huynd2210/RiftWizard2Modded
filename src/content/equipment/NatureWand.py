from .common import *

class NatureWand(Equipment):

	def on_init(self):
		self.name = "Nature Staff"
		self.slot = ITEM_SLOT_STAFF
		self.asset_name = 'nature_wand'

		self.tag_bonuses[Tags.Nature]['max_charges'] = 1
		self.tag_bonuses_pct[Tags.Nature]['minion_damage'] = 50
		self.tag_bonuses[Tags.Nature]['duration'] = 3

