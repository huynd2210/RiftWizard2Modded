from .common import *

class ThornItem(Equipment):

	def __init__(self, name, dtype):
		self.dtype = dtype
		Equipment.__init__(self)
		self.name = name

	def on_init(self):
		self.description = "Your summoned allies deal 6 [%s] damage to melee attackers" % self.dtype.name
		self.slot = ITEM_SLOT_AMULET
		self.global_triggers[EventOnUnitAdded] = self.on_unit_added

	def on_unit_added(self, evt):
		if evt.unit == self.owner:
			return

		if are_hostile(evt.unit, self.owner):
			return

		buff = Thorns(6, dtype=self.dtype)
		buff.buff_type = BUFF_TYPE_PASSIVE
		evt.unit.apply_buff(buff)

