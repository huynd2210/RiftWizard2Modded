from .common import *

class Flamenweaver(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_STAFF
		self.name = "The Flamenweaver"
		self.global_triggers[EventOnDamaged] = self.on_damage
		self.description = "Redeal half of all damage you deal with [enchantment] as [fire] damage."

	def on_damage(self, evt):
		if not isinstance(evt.source, Spell):
			return

		if Tags.Enchantment not in evt.source.tags:
			return

		if evt.source.owner != self.owner:
			return

		dmg = evt.damage // 2
		if dmg:
			evt.unit.deal_damage(dmg, Tags.Fire, self)	

