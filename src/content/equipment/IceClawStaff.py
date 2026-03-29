from .common import *

class IceClawStaff(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_STAFF
		self.name = "Icy Claw Staff"
		self.description = "Whenever a minion you control deals damage to an enemy, redeal half that much damage as [ice] damage."
		self.global_triggers[EventOnDamaged] = self.on_damage

	def on_damage(self, evt):
		if not evt.source:
			return

		if not evt.source.owner:
			return

		if evt.source.owner == self.owner:
			return

		if not are_hostile(self.owner, evt.unit):
			return

		if are_hostile(evt.source.owner, self.owner):
			return

		dmg = evt.damage // 2
		if dmg <= 0:
			return

		evt.unit.deal_damage(dmg, Tags.Ice, self)

