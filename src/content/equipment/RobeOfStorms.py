from .common import *

class RobeOfStorms(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_ROBE
		self.name = "Robe of Storms"
		self.resists[Tags.Ice] = 50
		self.resists[Tags.Lightning] = 50
		self.global_triggers[EventOnDamaged] = self.on_damage

		self.description = "Whenever an enemy takes [ice] or [lightning] damage, gain 1 SH up to a max of 1"

	def on_damage(self, evt):
		if not are_hostile(self.owner, evt.unit):
			return

		if evt.damage_type not in [Tags.Ice, Tags.Lightning]:
			return

		if self.owner.shields < 1:
			self.owner.add_shields(1)

