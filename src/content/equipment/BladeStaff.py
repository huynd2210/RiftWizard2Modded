from .common import *

class BladeStaff(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_STAFF
		self.name = "The Bladestaff"
		self.global_bonuses['damage'] = 6

