from .common import *

class HordeLordStaff(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_STAFF
		self.name = "Banner of the Horde"
		self.global_bonuses['num_summons'] = 2

