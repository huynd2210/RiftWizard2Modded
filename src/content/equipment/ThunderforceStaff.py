from .common import *

class ThunderforceStaff(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_STAFF
		self.name = "Thunderforce Staff"
		self.conversions[Tags.Lightning][Tags.Physical] = .5
		self.description = "Half of all [lightning] damage dealt to enemies is redealt as [physical] damage."

