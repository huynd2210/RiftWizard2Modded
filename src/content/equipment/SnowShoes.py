from .common import *

class SnowShoes(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_BOOTS
		self.name = "Snow Shoes"
		self.description = "Whenever a unit is frozen, you heal for 2 HP"
		self.global_triggers[EventOnBuffApply] = self.on_buff

	def on_buff(self, evt):
		if not isinstance(evt.buff, FrozenBuff):
			return

		self.owner.level.queue_spell(self.do_heal())

	def do_heal(self):
		self.owner.heal(2, self)
		yield


