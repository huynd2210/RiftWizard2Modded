from .common import *

class TimeStriders(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_BOOTS
		self.name = "Timestriders"
		self.description = "Upon entering a level, all enemies are stunned for 1 turns"

		self.owner_triggers[EventOnUnitAdded] = self.on_enter


	def on_enter(self, evt):
		for u in self.owner.level.units:
			if are_hostile(self.owner, u):
				u.apply_buff(Stun(), 1)

