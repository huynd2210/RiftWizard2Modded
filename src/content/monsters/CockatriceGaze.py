from Level import *

from CommonContent import *

import random


class CockatriceGaze(Spell):

	def __init__(self):
		Spell.__init__(self)
		self.name = "Stone Gaze"
		self.range = 12
		self.cool_down = 10

	def cast(self, x, y):
		start = Point(self.caster.x, self.caster.y)
		target = Point(x, y)

		for point in Bolt(self.caster.level, start, target):
			self.caster.level.flash(point.x, point.y, Tags.Petrification.color)
			yield

		unit = self.caster.level.get_unit_at(x, y)
		unit.apply_buff(PetrifyBuff(), 3)
		yield

	def get_description(self):
		return "Petrifies target for 3 turns"
