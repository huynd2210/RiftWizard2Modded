import random
import Level as _Level
from Item import Sprite
from .Prop import Prop

class PlaceOfPower(Prop):

	def __init__(self, tag=None):
		if not tag:
			tag = random.choice(_Level.Knowledges)
		self.tag = tag
		self.name = "%s Circle" % self.tag.name
		self.sprite = Sprite(chr(247), self.tag.color)
		self.description = '%s spells, spell upgrades, and passive skills are 1SP cheaper here' % self.tag.name
		self.asset = ['tiles', 'circleofpower', 'circleofpower']

	def on_player_enter(self, player):
		player.discount_tag = self.tag

	def on_player_exit(self, player):
		player.discount_tag = None
