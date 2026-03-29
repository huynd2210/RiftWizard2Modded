from .common import *

class Earthboots(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_BOOTS
		self.name = "Earthmeld Boots"
		self.description = "Gain 2 HP each turn unless you moved"
		self.last_pos = (-1, -1)

	def on_pre_advance(self):
		self.last_pos = (self.owner.x, self.owner.y)

	def on_advance(self):
		if self.last_pos == (self.owner.x, self.owner.y):
			self.owner.deal_damage(-2, Tags.Heal, self)

