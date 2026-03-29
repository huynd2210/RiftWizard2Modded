from .common import *

class RobeOfIce(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_ROBE
		self.name = "Robe of Ice"

		self.resists[Tags.Ice] = 50
		self.resists[Tags.Fire] = 25
		self.tag_bonuses[Tags.Ice]['duration'] = 3
		self.tag_bonuses_pct[Tags.Ice]['damage'] = 25

