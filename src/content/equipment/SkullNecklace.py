from .common import *

class SkullNecklace(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_AMULET
		self.name = "Skull Necklace"
		self.description = "Whenever you cast a [dark] spell, all [undead] allies gain +1 damage for 25 turns."
		self.owner_triggers[EventOnSpellCast] = self.on_cast

	def on_cast(self, evt):
		if Tags.Dark not in evt.spell.tags:
			return

		for u in self.owner.level.units:
			if are_hostile(u, self.owner) or u == self.owner:
				continue

			if Tags.Undead not in u.tags:
				continue

			u.apply_buff(BloodrageBuff(1), 25)

