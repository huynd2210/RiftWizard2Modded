from .common import *

class BasiliskScaleMail(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_ROBE
		self.name = "Basilisk Scale Armor"

		self.resists[Tags.Physical] = 25

		self.owner_triggers[EventOnDamaged] = self.on_damaged
		self.description = "On taking damage, the source is petrified for 1 turn"

	def on_damaged(self, evt):
		if not evt.source:
			return

		if not evt.source.owner:
			return

		if evt.source.owner == self.owner:
			return

		evt.source.owner.apply_buff(PetrifyBuff(), 2)
		

