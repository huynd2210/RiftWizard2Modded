from Level import *

from CommonContent import *

import random


class VolcanoTurtleBuff(Buff):

	def on_init(self):
		self.description = ("Spews 3 meteors each turn at random locations within a radius of 6.\n\n"
						    "The meteors create explosions with 2 tiles radii, dealing 8 fire damage.\n\n"
						    "Tiles directly hit take 11 additional physical damage and become floor tiles.\n\n"
						    "Enemies directly hit are stunned for 1 turn.")
		self.name = "Volcano Shell"

	def on_advance(self):

		possible_points = [p for p in self.owner.level.get_points_in_ball(self.owner.x, self.owner.y, 6) if distance(p, self.owner) > 1]
		for i in range(3):
			p = random.choice(possible_points)

			self.owner.level.queue_spell(self.meteor(p))

	def can_threaten(self, x, y):
		return distance(self.owner, Point(x, y)) <= 8

	def meteor(self, target):

		self.owner.level.make_floor(target.x, target.y)
		self.owner.level.deal_damage(target.x, target.y, 11, Tags.Physical, self)
		unit = self.owner.level.get_unit_at(target.x, target.y)
		if unit:
			unit.apply_buff(Stun(), 1)

		self.owner.level.show_effect(0, 0, Tags.Sound_Effect, 'hit_enemy')
		yield

		for stage in Burst(self.owner.level, target, 2):
			for point in stage:
				damage = 8
				self.owner.level.deal_damage(point.x, point.y, damage, Tags.Fire, self)
		yield
