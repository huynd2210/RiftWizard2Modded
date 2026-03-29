from .common import *

class StaffOfSummer(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_STAFF
		self.name = "Staff of Summer"
		self.tag_bonuses_pct[Tags.Fire]['duration'] = 50
		self.tag_bonuses_pct[Tags.Nature]['duration'] = 50
		self.tag_bonuses_pct[Tags.Fire]['minion_duration'] = 50
		self.tag_bonuses_pct[Tags.Nature]['minion_duration'] = 50

		self.description = "Summons a friendly swarm of fire flies and a friendly fire spirit at the start of each level."

		self.owner_triggers[EventOnUnitAdded] = self.on_unit_added

	def on_unit_added(self, evt):
		flies = FireFlies()
		apply_minion_bonuses(self, flies)
		self.summon(flies)

		spirit = FireSpirit()
		apply_minion_bonuses(self, spirit)
		self.summon(spirit)

	def get_extra_examine_tooltips(self):
		return [FireFlies(), FireSpirit()]

