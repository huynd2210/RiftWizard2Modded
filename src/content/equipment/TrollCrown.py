from .common import *

class TrollCrown(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_HEAD
		self.name = "Troll Crown"
		self.description = "Start each level with a friendly troll spawner"
		self.owner_triggers[EventOnUnitAdded] = self.on_start

	def on_start(self, evt):
		for _ in range(1):
			lair = monster_spawner(Troll)
			apply_minion_bonuses(self, lair)
			self.summon(lair, sort_dist=False)

	def get_extra_examine_tooltips(self):
		return [Troll()]

