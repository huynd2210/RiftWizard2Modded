from .common import *

class ElementalCrown(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_HEAD
		self.name = "Elemental Crown"
		self.description = "Start level with a chaos spirit lair."
		self.resists[Tags.Lightning] = 25
		self.resists[Tags.Fire] = 25
		self.resists[Tags.Ice] = 25

		self.owner_triggers[EventOnUnitAdded] = self.on_unit_added

	def on_unit_added(self, evt):	
		lair = monster_spawner(ChaosSpirit)
		apply_minion_bonuses(self, lair)
		self.summon(lair, sort_dist=False)

	def get_extra_examine_tooltips(self):
		return [ChaosSpirit()]

