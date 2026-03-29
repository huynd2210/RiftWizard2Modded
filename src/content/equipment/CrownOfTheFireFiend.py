from .common import *

class CrownOfTheFireFiend(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_HEAD
		self.name = "Fire Fiend Crown"
		self.description = "Start each level with 2 fire imp spawners"
		self.resists[Tags.Fire] = 25
		self.resists[Tags.Dark] = 25
		self.owner_triggers[EventOnUnitAdded] = self.on_unit_added

	def on_unit_added(self, evt):
		for _ in range(2):
			lair = monster_spawner(FireImp)
			apply_minion_bonuses(self, lair)
			self.summon(lair, sort_dist=False)

	def get_extra_examine_tooltips(self):
		return [FireImp()]

