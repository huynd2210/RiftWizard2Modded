from .common import *

class EyeHelm(Equipment):

	def on_init(self):
		self.name = "Eye Helm"
		self.slot = ITEM_SLOT_HEAD
		self.description = "Whenever you cast an [eye] spell, gain 3 SH, up to a maximum of 20."
		self.owner_triggers[EventOnSpellCast] = self.on_cast

	def on_cast(self, evt):
		if Tags.Eye in evt.spell.tags:
			self.owner.add_shields(3)

