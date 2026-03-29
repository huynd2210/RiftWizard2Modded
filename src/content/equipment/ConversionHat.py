from .common import *

class ConversionHat(Equipment):

	def __init__(self, prng):
		self.prng = prng
		Equipment.__init__(self)

	def on_init(self):

		self.slot = ITEM_SLOT_HEAD

		tags = self.prng.sample(hat_tag_names, k=2)
		self.from_tag, from_name = tags[0]
		self.to_tag, to_name = tags[1]

		self.name = ("%s%s Cap" % (from_name, to_name)).capitalize()

		self.description = "Redeal 50%% of [%s] damage dealt to enemies as [%s] damage" % (self.from_tag.name, self.to_tag.name)
		self.conversions[self.from_tag][self.to_tag] = .5

		self.asset_name = 'damage_conversion_hat'
		self.recolor_primary = self.from_tag.color
		self.recolor_secondary = self.to_tag.color

