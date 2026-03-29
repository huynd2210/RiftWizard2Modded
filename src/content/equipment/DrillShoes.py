from .common import *

class DrillShoes(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_BOOTS
		self.name = "Drill Shoes"
		self.description = "Grants Burrowing"

	# Wont work if other stuff starts messing with the wizard's flyingness
	def on_applied(self, owner):
		self.owner.burrowing = True

	def on_unapplied(self):
		self.owner.burrowing = False

