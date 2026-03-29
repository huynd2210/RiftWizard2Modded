from .common import *

class Bloodruby(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_AMULET
		self.name = "Blood Ruby"

		self.tag_bonuses_pct[Tags.Blood]['damage'] = 30
		self.tag_bonuses[Tags.Blood]['range'] = 1

