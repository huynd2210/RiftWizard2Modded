from .common import *

class TagHelm(Equipment):

	def __init__(self, tag):
		Equipment.__init__(self)
		self.tag = tag
		self.slot = ITEM_SLOT_HEAD
		self.name = "%s Helm" % self.tag.name

		resist = self.tag
		if resist == Tags.Nature or resist == Tags.Metallic:
			resist = Tags.Physical

		self.resists[resist] = 25
		self.tag_bonuses_pct[self.tag]['damage'] = 25
		self.tag_bonuses[self.tag]['range'] = 1

