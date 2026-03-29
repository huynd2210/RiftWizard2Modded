from .common import *

class IceWand(Equipment):

	def on_init(self):
		self.name = "Ice Staff"
		self.slot = ITEM_SLOT_STAFF
		self.asset_name = 'ice_wand'

		self.tag_bonuses_pct[Tags.Ice]['damage'] = 50
		self.tag_bonuses[Tags.Ice]['minion_duration'] = 3
		self.tag_bonuses_pct[Tags.Ice]['duration'] = 50

