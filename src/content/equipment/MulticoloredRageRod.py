from .common import *

class MulticoloredRageRod(Equipment):

	def on_init(self):
		self.name = "Multicolored Rage Rod"
		self.slot = ITEM_SLOT_STAFF
		self.owner_triggers[EventOnSpellCast] = self.on_cast
		self.owner_triggers[EventOnUnitAdded] = self.on_add

		self.tags_seen = set()
		self.description = "All spells and skills gain +1 damage for each unique tag amongst all the spells you have cast this level."

	def on_cast(self, evt):
		for t in evt.spell.tags:
			if t not in self.tags_seen:
				rage = BloodrageBuff(1)
				rage.buff_type = BUFF_TYPE_BLESS
				self.owner.apply_buff(rage)
				self.tags_seen.add(t)

	def on_add(self, evt):
		self.tags_seen.clear()

