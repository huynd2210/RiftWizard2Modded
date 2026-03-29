from .common import *

class CrownOfTheIronFiend(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_HEAD
		self.name = "Iron Fiend Crown"
		self.description = "Start each level with 2 iron imp spawners"
		self.resists[Tags.Physical] = 25
		self.resists[Tags.Dark] = 25
		self.owner_triggers[EventOnUnitAdded] = self.on_unit_added

	def on_unit_added(self, evt):
		for _ in range(2):
			lair = monster_spawner(IronImp)
			apply_minion_bonuses(self, lair)
			self.summon(lair, sort_dist=False)

	def get_extra_examine_tooltips(self):
		return [IronImp()]

