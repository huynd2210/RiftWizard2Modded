from .common import *

class GeometerStaff(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_STAFF
		self.name = "Geometer's Staff"
		self.global_bonuses['radius'] = 1
		self.global_bonuses['range'] = 1

