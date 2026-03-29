from .common import *

class FingerSix(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_AMULET
		self.name = "Finger 6"

		self.global_bonuses['num_summons'] = 1
		self.global_bonuses['num_targets'] = 1

