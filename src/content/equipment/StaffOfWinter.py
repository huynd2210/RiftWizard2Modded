from .common import *

class StaffOfWinter(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_STAFF
		self.name = "Staff of Winter"
		self.tag_bonuses_pct[Tags.Ice]['duration'] = 50
		self.tag_bonuses_pct[Tags.Nature]['duration'] = 50
		self.tag_bonuses_pct[Tags.Ice]['minion_duration'] = 50
		self.tag_bonuses_pct[Tags.Nature]['minion_duration'] = 50

		self.description = "Summons one friendly polar bear and one friendly storm spirit at the start of each level."

		self.owner_triggers[EventOnUnitAdded] = self.on_unit_added

	def on_unit_added(self, evt):
		bear = PolarBear()
		apply_minion_bonuses(self, bear)
		self.summon(bear)

		spirit = StormSpirit()
		apply_minion_bonuses(self, spirit)
		self.summon(spirit)

	def get_extra_examine_tooltips(self):
		return [PolarBear(), StormSpirit()]

