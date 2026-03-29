from .common import *

class GenericFrenzyStack(Buff):

	def __init__(self, tag, damage):
		Buff.__init__(self)
		self.name = "%s Frenzy" % tag.name
		self.color = tag.color
		self.stack_type = STACK_INTENSITY
		self.tag_bonuses[tag]['damage'] = damage

