from Level import *

from CommonContent import *

import random


class NecromancyBuff(Buff):

	def on_applied(self, owner):
		self.global_triggers[EventOnDeath] = self.on_death
		self.radius = 10

	def on_death(self, death_event):
		if Tags.Living in death_event.unit.tags: 
			self.owner.level.queue_spell(self.raise_skeleton(death_event.unit))

	def raise_skeleton(self, unit):
		raise_skeleton(self.owner, unit)
		yield

	def get_tooltip(self):
		return "Whenever a non-undead unit dies, raises that unit as a skeleton."
