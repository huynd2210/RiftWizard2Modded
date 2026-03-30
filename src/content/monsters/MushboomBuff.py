from Level import *

from CommonContent import *

import random


class MushboomBuff(Buff):

	def __init__(self, buff, apply_duration):
		self.buff = buff
		self.apply_duration = apply_duration
		Buff.__init__(self)

	def on_init(self):
		self.owner_triggers[EventOnDeath] = self.on_death
		self.description = "On death, applies %d turns of %s to adjacent units" % (self.apply_duration, self.buff().name)
		self.name = "Mushboom Burst"
		
	def on_death(self, evt):
		self.owner.level.queue_spell(self.explode(self.owner.level, self.owner.x, self.owner.y))

	def explode(self, level, x, y):
		for p in level.get_points_in_rect(x - 1, y - 1, x + 1, y + 1):
			level.show_effect(p.x, p.y, Tags.Poison)
			unit = level.get_unit_at(p.x, p.y)
			if unit:
				unit.apply_buff(self.buff(), self.apply_duration)

		yield
