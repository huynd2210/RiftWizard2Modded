from .common import *

class HolyVestments(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_ROBE
		self.name = "Holy Vestments"
		self.description = "Start each level with 7 SH."

	def on_unit_added(self, evt):
		self.owner.add_shields(7
			)

