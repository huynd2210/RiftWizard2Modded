from .common import *

class SorceryWand(Equipment):

	def on_init(self):
		self.name = "Sorcery Staff"
		self.slot = ITEM_SLOT_STAFF
		self.asset_name = 'sorcery_wand'

		self.tag_bonuses_pct[Tags.Sorcery]['damage'] = 50
		self.tag_bonuses[Tags.Sorcery]['range'] = 2
		self.tag_bonuses[Tags.Sorcery]['radius'] = 1
		self.tag_bonuses[Tags.Sorcery]['num_targets'] = 1

