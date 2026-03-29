from .common import *

class ArmorOfSouls(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_ROBE
		self.name = "Soulmail"
		
		self.resists[Tags.Physical] = 25
		self.resists[Tags.Dark] = 25
		self.resists[Tags.Arcane] = 25

		self.global_triggers[EventOnDeath] = self.on_death

		self.description = "Whenever a [living] unit dies, gain 1 SH, up to a max of 2"

	def on_death(self, evt):
		if Tags.Living not in evt.unit.tags:
			return

		if self.owner.shields < 2:
			self.owner.add_shields(1)

