from .common import *

class AmuletOfUndeath(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_AMULET
		self.name = "Amulet of Undeath"
		self.description = "Undead allies regenerate 3 HP per turn"

	def on_advance(self):
		for u in self.owner.level.units:
			if u == self.owner:
				continue
			if are_hostile(u, self.owner):
				continue
			if Tags.Undead not in u.tags:
				continue
			if u.cur_hp >= u.max_hp:
				continue

			u.deal_damage(-3, Tags.Heal, self)

