from .common import *

class SummonShoes(Equipment):

	def __init__(self, steps, spawn_fn, name):
		self.spawn_fn = spawn_fn
		self.steps = steps
		Equipment.__init__(self)
		self.name = name

	def on_init(self):
		self.slot = ITEM_SLOT_BOOTS
		self.description = "Every %d steps, summon a %s" % (self.steps, self.spawn_fn().name)
		self.charges = 0
		self.owner_triggers[EventOnMoved] = self.on_move
		self.owner_triggers[EventOnUnitAdded] = self.on_enter_level

	def on_move(self, evt):
		if evt.teleport:
			return

		self.charges += 1
		if self.charges >= self.steps:
			unit = self.spawn_fn()
			apply_minion_bonuses(self, unit)
			self.summon(unit)
			self.charges = 0

	def on_enter_level(self, evt):
		self.charges = 0

	def get_extra_examine_tooltips(self):
		return [self.spawn_fn()]

