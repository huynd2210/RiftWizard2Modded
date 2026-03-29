from .common import *

class ArcaneWand(Equipment):

	def on_init(self):
		self.name = "Arcane Staff"
		self.slot = ITEM_SLOT_STAFF
		self.asset_name = 'arcane_wand'

		self.tag_bonuses[Tags.Arcane]['max_charges'] = 1
		self.tag_bonuses_pct[Tags.Arcane]['damage'] = 50
		self.tag_bonuses_pct[Tags.Arcane]['minion_damage'] = 50
		self.tag_bonuses[Tags.Arcane]['range'] = 2

