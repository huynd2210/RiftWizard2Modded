from .common import *

class RealityAnchor(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_AMULET
		self.name = "Reality Anchor"
		self.global_bonuses['minion_duration'] = 3

