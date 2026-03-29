from .common import *

class PetSigil(Equipment):

	def __init__(self, spawn_fn):
		self.spawn_fn = spawn_fn
		self.example = spawn_fn()
		Equipment.__init__(self)

	def on_init(self):
		self.name = "%s Sigil" % self.example.name
		self.description = "Start each level with a %s spawner" % self.example.name
		self.owner_triggers[EventOnUnitAdded] = self.on_add
		self.slot = ITEM_SLOT_AMULET
		self.asset_name = "trinket_sigil"

	def on_add(self, evt):
		monster = monster_spawner(self.spawn_fn)
		apply_minion_bonuses(self, monster)
		self.summon(monster)

	def get_extra_examine_tooltips(self):
		return [self.spawn_fn()]

