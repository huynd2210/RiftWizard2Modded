from .common import *

class FireWand(Equipment):

	def on_init(self):
		self.name = "Fire Staff"
		self.slot = ITEM_SLOT_STAFF
		self.asset_name = 'fire_wand'

		self.tag_bonuses_pct[Tags.Fire]['damage'] = 50
		self.tag_bonuses_pct[Tags.Fire]['minion_damage'] = 50
		self.tag_bonuses[Tags.Fire]['radius'] = 1

