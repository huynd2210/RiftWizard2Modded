from .common import *

class FlylordStaff(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_STAFF
		self.name = "Filthlord Staff"
		self.description = "Whenever you cast a level 1 or 2 [dark] spell, summon a fly swarm.\nWhenever you cast a level 3 or higher [dark] spell, summon a bag of bugs."
		self.owner_triggers[EventOnSpellCast] = self.on_spell_cast

	def on_spell_cast(self, evt):
		if Tags.Dark not in evt.spell.tags:
			return

		if evt.spell.level <= 2:
			unit = FlyCloud()
		else:
			unit = BagOfBugs()

		apply_minion_bonuses(self, unit)
		self.summon(unit)

	def get_extra_examine_tooltips(self):
		return [FlyCloud(), BagOfBugs()]

