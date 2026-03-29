from .common import *

class BloodburnStaff(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_STAFF
		self.name = "Bloodburn Staff"
		self.conversions[Tags.Fire][Tags.Poison] = .5
		self.description = "Half of all [fire] damage dealt to enemies is redealt as [poison] damage."

