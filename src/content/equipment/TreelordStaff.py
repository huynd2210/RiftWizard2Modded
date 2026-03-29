from .common import *

class TreelordStaff(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_STAFF
		self.name = "Treelord Staff"
		self.description = "Whenever you cast a level 1 or 2 [nature] spell, summon a spriggan.\nWhenever you cast a level 3 or higher [nature] spell, summon a treant."
		self.owner_triggers[EventOnSpellCast] = self.on_spell_cast

	def on_spell_cast(self, evt):
		if Tags.Nature not in evt.spell.tags:
			return

		if evt.spell.level <= 2:
			unit = Spriggan()
		else:
			unit = Treant()

		apply_minion_bonuses(self, unit)
		self.summon(unit)

	def get_extra_examine_tooltips(self):
		return [Spriggan(), Treant()]

