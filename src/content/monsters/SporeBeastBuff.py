from Level import *

from CommonContent import *

import random


class SporeBeastBuff(Buff):

	def on_init(self):
		self.name = "Spores"
		self.healing = 8
		self.radius = 2
		self.owner_triggers[EventOnDamaged] = self.on_damage_taken

	def on_damage_taken(self, event):
		if random.random() < .3:
			self.owner.level.queue_spell(self.heal_burst())

	def heal_burst(self):
		for stage in Burst(self.owner.level, Point(self.owner.x, self.owner.y), self.radius):
			for p in stage:
				self.owner.level.deal_damage(p.x, p.y, -self.healing, Tags.Heal, self)
			yield

	def get_tooltip(self):
		return "When damaged, has a 30%% chance to heal all units within %d tiles %d HP" % (self.radius, self.healing)
