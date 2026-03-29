from .common import *

class HunterCrown(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_HEAD
		self.name = "Marksman Cap"
		self.global_bonuses['range'] = 2
		self.global_bonuses['minion_range'] = 1

