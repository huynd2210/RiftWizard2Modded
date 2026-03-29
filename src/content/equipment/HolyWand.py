from .common import *

class HolyWand(Equipment):

	def on_init(self):
		self.name = "Holy Staff"
		self.slot = ITEM_SLOT_STAFF
		self.asset_name = 'holy_wand'

		self.tag_bonuses[Tags.Holy]['max_charges'] = 1
		self.tag_bonuses_pct[Tags.Holy]['minion_duration'] = 50
		self.tag_bonuses_pct[Tags.Holy]['duration'] = 50
		self.tag_bonuses[Tags.Holy]['minion_range'] = 2

