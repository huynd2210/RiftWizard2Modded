from .common import *

class VampireScepte(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_STAFF
		self.name = "Vampire Wand"

		for tag in [Tags.Blood, Tags.Dark]:
			self.tag_bonuses[tag]['max_charges'] = 1
			self.tag_bonuses[tag]['range'] = 1
			self.tag_bonuses_pct[tag]['minion_damage'] = 25

