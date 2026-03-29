from .common import *

class WingedBoots(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_BOOTS
		self.name = "Winged Shoes"
		self.description = "Grants Flying"

	# Wont work if other stuff starts messing with the wizard's flyingness
	def on_applied(self, owner):
		self.owner.flying = True

	def on_unapplied(self):
		self.owner.flying = False

