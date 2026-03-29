from .common import *

class GenericOculusDebuff(Buff):

	def __init__(self, tag):
		Buff.__init__(self)
		self.buff_type = BUFF_TYPE_CURSE
		self.color = tag.color
		self.name = "%s Weakness" % tag.name
		self.stack_type = STACK_NONE
		self.resists[tag] = -25

