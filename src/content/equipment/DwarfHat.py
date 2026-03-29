from .common import *

class DwarfHat(Equipment):

	def on_init(self):
		self.name = "Dwarf Hat"
		self.slot = ITEM_SLOT_HEAD

		self.description = "Each level, when you cast your seventh unique spell, summon 7 duergar."

		self.spells = set()

		self.owner_triggers[EventOnSpellCast] = self.on_cast
		self.owner_triggers[EventOnUnitAdded] = self.on_enter


	def on_cast(self, evt):
		
		if evt.spell in self.spells:
			return

		self.spells.add(evt.spell)
		
		if len(self.spells) == 7:
			self.owner.level.queue_spell(self.do_summon())

	def do_summon(self):
		for _ in range(7):
			dwarf = Dwarf()
			self.summon(dwarf)
			yield

	def on_enter(self, evt):
		self.spells.clear()

