from .common import *

class AetherlordStaff(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_STAFF
		self.name = "Aetherlord Staff"
		self.description = "Whenever you cast a level 1 or 2 [arcane] spell, summon a boggart.\nWhenever you cast a level 3 or higher [arcane] spell, summon a phase spider."
		self.owner_triggers[EventOnSpellCast] = self.on_spell_cast

	def on_spell_cast(self, evt):
		if Tags.Arcane not in evt.spell.tags:
			return

		if evt.spell.level <= 2:
			unit = Boggart()
		else:
			unit = PhaseSpider()

		apply_minion_bonuses(self, unit)
		self.summon(unit)

	def get_extra_examine_tooltips(self):
		return [Boggart(), PhaseSpider()]

