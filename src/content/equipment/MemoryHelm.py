from .common import *

class MemoryHelm(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_HEAD
		self.name = "Brain Hat"
		self.global_bonuses['max_charges'] = 1

