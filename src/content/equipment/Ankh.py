from .common import *

class Ankh(Equipment): 

	def on_init(self):
		self.slot = ITEM_SLOT_AMULET
		self.name = "Ankh"
		self.description = "Each turn, each of your minions deals [1_holy:holy] damage to a random adjacent enemy"

	def on_advance(self):
		for u in self.owner.level.units:
			if are_hostile(u, self.owner):
				continue
			if u == self.owner:
				continue

			for w in self.owner.level.get_units_in_ball(u, 1, diag=True):
				if not are_hostile(w, self.owner):
					continue

				w.deal_damage(1, Tags.Holy, self)

