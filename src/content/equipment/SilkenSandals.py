from .common import *

class SilkenSandals(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_BOOTS
		self.name = "Silken Sandals"
		self.description = "Whenever you take a step, you gain 1 SH"
		self.owner_triggers[EventOnMoved] = self.on_move

	def on_move(self, evt):
		if evt.teleport:
			return

		self.owner.add_shields(1)


