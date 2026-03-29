from .common import *

class ArcaneAmplifier(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_STAFF
		self.name = "Arcane Amplifier"
		self.description = "Redeal half of all damage you deal with [sorcery] as [arcane] damage."
		self.global_triggers[EventOnDamaged] = self.on_damage

	def on_damage(self, evt):
		if not evt.source:
			return

		if not hasattr(evt.source, "tags"):
			return

		if Tags.Sorcery not in evt.source.tags:
			return

		if evt.source.owner != self.owner:
			return

		dmg = evt.damage // 2
		if dmg:
			evt.unit.deal_damage(dmg, Tags.Arcane, self)

