from .common import *

class EnchantmentWand(Equipment):

	def on_init(self):
		self.name = "Enchantment Staff"
		self.slot = ITEM_SLOT_STAFF
		self.asset_name = 'enchantment_wand'

		self.tag_bonuses_pct[Tags.Enchantment]['duration'] = 50 
		self.tag_bonuses_pct[Tags.Enchantment]['damage'] = 25 
		self.tag_bonuses[Tags.Enchantment]['max_charges'] = 1

