from .common import *

class StormtrollArmor(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_ROBE
		self.name = "Stormtroll Armor"

		self.resists[Tags.Lightning] = 50
		self.description = "Regenerate 1 HP each turn"

	def on_advance(self):
		if self.owner.cur_hp < self.owner.max_hp:
			self.owner.deal_damage(-1, Tags.Heal, self)

