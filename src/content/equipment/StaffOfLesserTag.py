from .common import *

class StaffOfLesserTag(Equipment):

	def __init__(self, tag):
		self.tag = tag
		Equipment.__init__(self)

	def on_init(self):
		self.slot = ITEM_SLOT_STAFF
		self.name = '%s Staff' % self.tag.name
		self.tag_bonuses_pct[self.tag]['damage'] = 25
		self.tag_bonuses[self.tag]['max_charges'] = 1
		self.tag_bonuses[self.tag]['range'] = 1

