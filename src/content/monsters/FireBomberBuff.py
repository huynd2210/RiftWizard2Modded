from Level import *

from CommonContent import *

import random




class FireBomberBuff(Buff):

	def on_init(self):
		self.name = "Suicide Explosion"
		self.radius = 2
		self.damage = 12
		self.clusters = 0

	def on_applied(self, owner):
		self.owner_triggers[EventOnDeath] = self.on_death

	def on_death(self, death_event):
		self.owner.level.queue_spell(self.explode(self.owner.level, self.owner.x, self.owner.y))

	def explode(self, level, x, y):
		# This is a weird aoe b which matches cast range
		for point in self.owner.level.get_points_in_ball(self.owner.x, self.owner.y, self.radius):
			if not self.owner.level.can_see(self.owner.x, self.owner.y, point.x, point.y):
				continue
			self.owner.level.deal_damage(point.x, point.y, self.damage, Tags.Fire, self)


		for _ in range(self.clusters):
			p = self.owner.level.get_summon_point(self.owner.x, self.owner.y, sort_dist=False, radius_limit=2)
			if p:
				for q in self.owner.level.get_points_in_line(self.owner, p)[1:-1]:
					self.owner.level.deal_damage(q.x, q.y, 0, Tags.Fire, self)
				bomb = FireBomber()
				bomb.team = self.owner.team
				self.owner.level.add_obj(bomb, p.x, p.y)

		yield


from .FireBomber import FireBomber
