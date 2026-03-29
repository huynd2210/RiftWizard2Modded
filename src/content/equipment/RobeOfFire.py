from .common import *

class RobeOfFire(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_ROBE
		self.name = "Robe of Fire"

		self.resists[Tags.Fire] = 50
		self.resists[Tags.Ice] = 25
		self.tag_bonuses_pct[Tags.Fire]['damage'] = 25
		self.tag_bonuses_pct[Tags.Fire]['minion_damage'] = 25

