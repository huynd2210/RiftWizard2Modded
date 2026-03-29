from .common import *

class FlyCrown(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_HEAD
		self.name = "Crown of Beelzebub"
		self.description = "Start each level with 2 friendly bag of bugs spawners"
		self.owner_triggers[EventOnUnitAdded] = self.on_start

	def on_start(self, evt):
		for _ in range(2):
			lair = monster_spawner(BagOfBugs)
			apply_minion_bonuses(self, lair)
			self.summon(lair, sort_dist=False)

	def get_extra_examine_tooltips(self):
		return [BagOfBugs()]

