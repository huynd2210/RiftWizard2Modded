from .common import *

class Drakentooth(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_AMULET
		self.name = "Drakentooth"

		self.tag_bonuses[Tags.Dragon]['minion_damage'] = 9
		self.tag_bonuses[Tags.Dragon]['minion_range'] = 1

