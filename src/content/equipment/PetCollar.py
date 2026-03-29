from .common import *

class PetCollar(Equipment):

	def __init__(self, spawn_fn):
		self.spawn_fn = spawn_fn
		self.example = spawn_fn()
		Equipment.__init__(self)


	def on_init(self):
		self.name = "Exotic Pet"
		self.description = "Start each level with a %s" % self.example.name
		self.owner_triggers[EventOnUnitAdded] = self.on_add
		self.slot = ITEM_SLOT_AMULET

	def on_add(self, evt):
		monster = self.spawn_fn()
		apply_minion_bonuses(self, monster)
		self.summon(monster)

	def get_extra_examine_tooltips(self):
		return [self.spawn_fn()]

