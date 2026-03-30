from Level import *

from CommonContent import *

import random


class PoisonBomberBuff(Buff):

	def on_init(self):
		self.name = "Suicide Explosion"
		self.radius = 2
		self.damage = 15
		self.clusters = 0

	def on_applied(self, owner):
		self.owner_triggers[EventOnDeath] = self.on_death

	def on_death(self, death_event):
		self.owner.level.queue_spell(self.explode(self.owner.level, self.owner.x, self.owner.y))

	def explode(self, level, x, y):
		for point in self.owner.level.get_points_in_ball(self.owner.x, self.owner.y, self.radius):
			if not self.owner.level.can_see(self.owner.x, self.owner.y, point.x, point.y):
				continue
			self.owner.level.deal_damage(point.x, point.y, self.damage, Tags.Poison, self)

		yield
