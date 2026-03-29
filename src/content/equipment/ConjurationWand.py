from .common import *

class ConjurationWand(Equipment):

	def on_init(self):
		self.name = "Conjuration Staff"
		self.slot = ITEM_SLOT_STAFF
		self.asset_name = 'conjuration_wand'

		self.tag_bonuses_pct[Tags.Conjuration]['minion_damage'] = 25
		self.tag_bonuses_pct[Tags.Conjuration]['minion_health'] = 25
		self.tag_bonuses_pct[Tags.Conjuration]['minion_duration'] = 25
		self.tag_bonuses[Tags.Conjuration]['num_summons'] = 1

