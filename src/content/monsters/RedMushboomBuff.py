from Level import *

from CommonContent import *

import random


class RedMushboomBuff(Buff):

	def on_init(self):
		self.name = "Fire Spores"
		self.owner_triggers[EventOnDeath] = self.on_death
		self.description = "On death, deals 9 fire damage to adjacent units"

	def on_death(self, evt):
		self.owner.level.queue_spell(self.explode())

	def explode(self):
		for p in self.owner.level.get_adjacent_points(self.owner):
			self.owner.level.deal_damage(p.x, p.y, 9, Tags.Fire, self)
		yield
