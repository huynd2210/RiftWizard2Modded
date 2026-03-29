from .common import *

class Drakenstaff(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_STAFF
		self.name = "Drakenstaff"

		self.tag_bonuses[Tags.Dragon]['breath_damage'] = 12
		self.tag_bonuses[Tags.Dragon]['minion_range'] = 1
		self.tag_bonuses_pct[Tags.Dragon]['minion_health'] = 25

