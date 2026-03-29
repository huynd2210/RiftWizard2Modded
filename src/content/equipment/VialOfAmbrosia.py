from .common import *

class VialOfAmbrosia(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_AMULET
		self.name = "Vial of Ambrosia"
		self.description = "Whenever you enter a new level, gain immunity to stun effects for 10 turns."
		self.owner_triggers[EventOnUnitAdded] = self.on_unit_added

	def on_unit_added(self, evt):
		self.owner.apply_buff(StunImmune(), 10)

