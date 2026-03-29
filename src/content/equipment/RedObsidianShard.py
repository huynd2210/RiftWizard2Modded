from .common import *

class RedObsidianShard(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_AMULET
		self.name = "Red Obsidian Shard"
		self.description = "Each turn, each enemy adjacent to an allied [demon] or [undead] unit takes 2 [fire] damage."

	def on_advance(self):
		targets = set()
		# Build a list of enemies adjacent to allies
		for u in self.owner.level.units:
			if u == self.owner:
				continue
			if are_hostile(u, self.owner):
				continue
			if Tags.Undead not in u.tags and Tags.Demon not in u.tags:
				continue

			for w in self.owner.level.get_units_in_ball(u, radius=1, diag=True):
				if are_hostile(w, self.owner):
					targets.add(w)

		for u in targets:
			u.deal_damage(2, Tags.Fire, self)

