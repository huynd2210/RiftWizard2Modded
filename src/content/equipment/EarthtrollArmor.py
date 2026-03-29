from .common import *

class EarthtrollArmor(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_ROBE
		self.name = "Earthtroll Armor"

		self.resists[Tags.Physical] = 50
		self.description = "Regenerate 1 HP each turn"

	def on_advance(self):
		if self.owner.cur_hp < self.owner.max_hp:
			self.owner.deal_damage(-1, Tags.Heal, self)

