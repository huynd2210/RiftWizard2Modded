from .common import *

class RandomSheild(Equipment):

	def __init__(self, prng):
		self.prng = prng
		Equipment.__init__(self)

	def on_init(self):

		self.tag = self.prng.choice(damage_tags)

		self.name = "%s Shield" % self.tag.name
		self.resists[self.tag] = 25
		self.slot = ITEM_SLOT_AMULET

