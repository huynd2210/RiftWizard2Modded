from .common import *

class EvermeltingIcecube(Equipment):

	def on_init(self):
		self.name = "Evermelting Cube"
		self.slot = ITEM_SLOT_AMULET
		self.description = "Whenever an enemy is unfrozen, it is soaked for 3 turns"
		self.global_triggers[EventOnUnfrozen] = self.on_unfrozen

	def on_unfrozen(self, evt):
		if are_hostile(self.owner, evt.unit):
			evt.unit.apply_buff(SoakedBuff(), 3)

