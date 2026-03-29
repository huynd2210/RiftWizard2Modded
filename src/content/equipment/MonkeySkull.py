from .common import *

class MonkeySkull(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_AMULET
		self.name = "Monkey Skull Amulet"
		self.tag_bonuses[Tags.Sorcery]['duration'] = 3
		self.tag_bonuses[Tags.Conjuration]['radius'] = 1
		self.tag_bonuses[Tags.Enchantment]['minion_damage'] = 6

