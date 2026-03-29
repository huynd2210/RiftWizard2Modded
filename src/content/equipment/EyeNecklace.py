from .common import *

class EyeNecklace(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_AMULET
		self.name = "Eye Rock Pendant"
		self.tag_bonuses[Tags.Eye]['shot_cooldown'] = -1

