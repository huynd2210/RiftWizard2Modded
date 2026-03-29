from .common import *

class SpiritVisor(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_HEAD
		self.name = "Spirit Visor"
		self.resists[Tags.Arcane] = -25
		self.resists[Tags.Physical] = -25
		self.description = "Upon taking damage, gain 1 SH"
		self.owner_triggers[EventOnDamaged] = self.on_damaged

	def on_damaged(self, evt):
		if evt.damage <= 0:
			return

		self.owner.add_shields(1)

