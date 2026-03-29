from .common import *

class StoneMask(Equipment):

	def on_init(self):
		self.name = "Stone Mask"
		self.slot = ITEM_SLOT_HEAD
		self.description = "Each turn, petrify a random unpetrified enemy in line of sight for 3 turns"
		self.resists[Tags.Physical] = 25

	def on_advance(self):
		candidates = [u for u in self.owner.level.get_units_in_los(self.owner) if are_hostile(self.owner, u) and not u.has_buff(PetrifyBuff)]
		if not candidates:
			return

		target = random.choice(candidates)
		target.apply_buff(PetrifyBuff(), 3)

