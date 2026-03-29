from .common import *

class HedgewizShoes(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_BOOTS
		self.name = "Cantrip Clogs"
		self.description = "Every 7 steps, regain a charge of each level 1 spell you know"

		self.charges = 0
		self.owner_triggers[EventOnMoved] = self.on_move

	def on_move(self, evt):
		if evt.teleport:
			return
			
		self.charges += 1
		if self.charges >= 7:
			for s in self.owner.spells:
				if s.level == 1:
					s.refund_charges(1)
			self.charges = 0

