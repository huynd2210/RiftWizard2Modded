from .common import *

class CrownOfTheSparkFiend(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_HEAD
		self.name = "Spark Fiend Crown"
		self.description = "Start each level with 2 spark imp spawners"
		self.resists[Tags.Lightning] = 25
		self.resists[Tags.Dark] = 25
		self.owner_triggers[EventOnUnitAdded] = self.on_unit_added

	def on_unit_added(self, evt):
		for _ in range(2):
			lair = monster_spawner(SparkImp)
			apply_minion_bonuses(self, lair)
			self.summon(lair, sort_dist=False)

	def get_extra_examine_tooltips(self):
		return [SparkImp()]

