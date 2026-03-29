from .common import *

class JadeShard(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_AMULET
		self.name = "Jade Shard"
		self.description = "Each turn, each enemy adjacent to an allied [living] unit is poisoned for 3 turns."

	def on_advance(self):
		targets = set()
		# Build a list of enemies adjacent to allies
		for u in self.owner.level.units:
			if u == self.owner:
				continue
			if are_hostile(u, self.owner):
				continue
			if Tags.Living not in u.tags:
				continue

			for w in self.owner.level.get_units_in_ball(u, radius=1, diag=True):
				if are_hostile(w, self.owner):
					targets.add(w)

		for u in targets:
			u.apply_buff(Poison(), 3)

