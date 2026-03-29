from .common import *

class WarlordCrown(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_HEAD
		self.name = "Warlord Helm"
		self.global_bonuses['minion_damage'] = 4

