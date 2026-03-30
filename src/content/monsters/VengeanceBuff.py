from Level import *

from CommonContent import *

import random


class VengeanceBuff(Buff):

	def __init__(self, damage_type, damage, radius=4):
		self.damage_type = damage_type
		self.damage = damage
		self.radius = radius

		Buff.__init__(self)

	def on_init(self):
		self.color = Tags.Dark.color
		self.name = "Vengeance"
		self.description = "On death, deals %d %s damage to a random enemy up to %d tiles away" % (self.damage, self.damage_type.name, self.radius)
		self.owner_triggers[EventOnDeath] = self.on_death

	def can_threaten(self, x, y):
		return distance(self.owner, Point(x, y)) <= self.radius

	def on_death(self, evt):
		targets = self.owner.level.get_units_in_ball(self.owner, self.radius)
		targets = [u for u in targets if are_hostile(self.owner, u)]

		if targets:
			target = random.choice(targets)
			for p in self.owner.level.get_points_in_line(self.owner, target):
				self.owner.level.show_effect(p.x, p.y, self.damage_type, minor=True)
			target.deal_damage(self.damage, self.damage_type, self)
