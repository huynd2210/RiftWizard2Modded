from .common import *

class CoilOfCharging(Equipment):

	def __init__(self, name, hightag, lowtag):
		Equipment.__init__(self)
		self.name = name
		self.hightag = hightag
		self.lowtag = lowtag
		self.slot = ITEM_SLOT_AMULET
		self.description = "Whenever you cast a [%s] spell, gain a charge of a random lower level [%s] spell" % (hightag.name, lowtag.name)

	def on_init(self):
		self.owner_triggers[EventOnSpellCast] = self.on_cast

	def on_cast(self, evt):
		if self.hightag not in evt.spell.tags:
			return

		candidates = [s for s in self.owner.spells if self.lowtag in s.tags and s.cur_charges < s.get_stat('max_charges') and s.level < evt.spell.level]
		if not candidates:
			return

		choice = random.choice(candidates)
		choice.refund_charges(1)

