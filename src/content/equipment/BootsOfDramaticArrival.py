from .common import *

class BootsOfDramaticArrival(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_BOOTS
		self.name = "Boots of Dramatic Arrival"
		self.description = "Upon entering a rift, immediately casts your highest level self targeted spell for free."

		self.owner_triggers[EventOnUnitAdded] = self.on_enter

	def on_enter(self, evt):
		spells = [s for s in self.owner.spells if s.range == 0]
		if not spells:
			return

		max_level = max([s.level for s in spells])
		spells = [s for s in spells if s.level == max_level]

		choice = random.choice(spells)

		self.owner.level.act_cast(self.owner, choice, self.owner.x, self.owner.y, pay_costs=False)

