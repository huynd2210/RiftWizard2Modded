from .common import *

class VampiricVestments(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_ROBE
		self.name = "Vampiric Vestments"
		self.resists[Tags.Dark] = 50
		self.resists[Tags.Ice] = 50
		self.description = "Whenever a [Living] unit dies, gain 5 HP"
		self.global_triggers[EventOnDeath] = self.on_death

	def on_death(self, evt):
		if Tags.Living in evt.unit.tags:
			self.owner.deal_damage(-5, Tags.Heal, self)

