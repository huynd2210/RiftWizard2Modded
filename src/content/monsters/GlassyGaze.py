from Level import *

from CommonContent import *

import random


class GlassyGaze(Spell):

	def __init__(self):
		Spell.__init__(self)
		self.name = "Glassy Gaze"
		self.range = 12
		self.cool_down = 10
		self.duration = 3

	def cast(self, x, y):
		start = Point(self.caster.x, self.caster.y)
		target = Point(x, y)

		for point in Bolt(self.caster.level, start, target):
			self.caster.level.flash(point.x, point.y, Tags.Glassification.color)
			yield

		unit = self.caster.level.get_unit_at(x, y)
		unit.apply_buff(GlassPetrifyBuff(), self.duration)
		yield

	def get_description(self):
		return "Turns victim to glass for %d turns" % self.duration
