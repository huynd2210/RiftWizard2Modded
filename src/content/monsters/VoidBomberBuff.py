from Level import *

from CommonContent import *

import random




class VoidBomberBuff(Buff):

	def on_init(self):
		self.radius = 1
		self.clusters = 0
		self.name = "Suicide Explosion"

	def on_applied(self, owner):
		self.owner_triggers[EventOnDeath] = self.on_death

	def on_death(self, death_event):
		self.owner.level.queue_spell(self.explode(self.owner.level, self.owner.x, self.owner.y))

	def get_tooltip(self):
		if self.clusters:
			return "Spawns %d void bombers on death" % self.clusters

	def explode(self, level, x, y):
		for p in level.get_points_in_rect(x - self.radius, y - self.radius, x + self.radius, y + self.radius):
			level.deal_damage(p.x, p.y, 12, Tags.Arcane, self)

			# Demolish the tile
			cur_tile = level.tiles[p.x][p.y]
			if not cur_tile.is_chasm:
				level.make_floor(p.x, p.y)

		for _ in range(self.clusters):
			p = self.owner.level.get_summon_point(self.owner.x, self.owner.y, sort_dist=False, radius_limit=2)
			if p:
				for q in self.owner.level.get_points_in_line(self.owner, p)[1:-1]:
					self.owner.level.deal_damage(q.x, q.y, 0, Tags.Arcane, self)
				bomb = VoidBomber()
				bomb.team = self.owner.team
				self.owner.level.add_obj(bomb, p.x, p.y)

		yield


from .VoidBomber import VoidBomber
