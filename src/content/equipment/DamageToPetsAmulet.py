from .common import *

class DamageToPetsAmulet(Equipment):

	def __init__(self, name, counter_max, dtype, spawn_fn):
		self.spawn_fn = spawn_fn
		self.dtype = dtype
		self.counter_max = counter_max
		self.counter = 0
		Equipment.__init__(self)
		self.name = name

	def on_init(self):
		example = self.spawn_fn()
		self.monster_name = example.name
		self.slot = ITEM_SLOT_AMULET

		self.owner_triggers[EventOnUnitAdded] = self.on_enter
		self.global_triggers[EventOnDamaged] = self.on_damage

	def get_description(self):
		return "For every %d [%s] damage dealt to enemies, summon a %s.\nCurrent: %d" % (self.counter_max, self.dtype.name, self.monster_name, self.counter)

	def on_enter(self, evt):
		self.counter = 0

	def on_damage(self, evt):
		if not are_hostile(self.owner, evt.unit):
			return

		if evt.damage_type != self.dtype:
			return

		self.counter += evt.damage
		while self.counter > self.counter_max:
			unit = self.spawn_fn()
			self.summon(unit)
			self.counter -= self.counter_max

	def get_extra_examine_tooltips(self):
		return [self.spawn_fn()]

