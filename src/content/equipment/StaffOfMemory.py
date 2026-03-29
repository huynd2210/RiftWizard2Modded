from .common import *

class StaffOfMemory(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_STAFF
		self.name = "Memory Staff"
		self.global_bonuses_pct['max_charges'] = 100

