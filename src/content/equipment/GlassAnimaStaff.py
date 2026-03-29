from .common import *

class GlassAnimaStaff(Equipment):

	def on_init(self):
		self.name = "Glassy Fae Staff"
		self.slot = ITEM_SLOT_STAFF
		self.description = "Whenever a glassified enemy takes physical damage, it is unglassified and a glass faery is summoned."
		self.global_triggers[EventOnDamaged] = self.on_damage

	def on_damage(self, evt):
		if not are_hostile(self.owner, evt.unit):
			return

		if not evt.unit.has_buff(GlassPetrifyBuff):
			return

		if evt.damage_type != Tags.Physical:
			return

		evt.unit.remove_buff(GlassPetrifyBuff)

		faery = FairyGlass()
		self.summon(faery, target=evt.unit)

