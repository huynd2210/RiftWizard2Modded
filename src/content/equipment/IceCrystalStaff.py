from .common import *

class IceCrystalStaff(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_STAFF
		self.name = "Ice Crystal Staff"
		self.conversions[Tags.Ice][Tags.Arcane] = .5
		self.description = "Half of all [ice] damage dealt to enemies is redealt as [arcane] damage."

