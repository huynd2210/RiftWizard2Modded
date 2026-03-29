from .common import *

class LightningWand(Equipment):

	def on_init(self):
		self.name = "Lightning Staff"
		self.slot = ITEM_SLOT_STAFF
		self.asset_name = 'lightning_wand'

		self.tag_bonuses[Tags.Lightning]['damage'] = 7
		self.tag_bonuses[Tags.Lightning]['range'] = 2
		self.tag_bonuses[Tags.Lightning]['num_targets'] = 1
		self.tag_bonuses[Tags.Lightning]['minion_damage'] = 4

