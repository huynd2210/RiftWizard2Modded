from .common import *

class Kettlestaff(Equipment):

	def on_init(self):
		self.name = "The Boiler"
		self.slot = ITEM_SLOT_STAFF
		self.description = "Each turn, all soaked enemies take [9_fire:fire] damage."

	def on_advance(self):
		for u in self.owner.level.units:
			if are_hostile(self.owner, u) and u.has_buff(SoakedBuff):
				u.deal_damage(9, Tags.Fire, self)

