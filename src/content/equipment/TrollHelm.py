from .common import *

class TrollHelm(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_HEAD
		self.name = "Troll Helm"
		self.resists[Tags.Fire] = -25
		self.description = "Regenerate 2 HP per turn"

	def on_advance(self):
		if self.owner.cur_hp < self.owner.max_hp:
			self.owner.deal_damage(-2, Tags.Heal, self)

