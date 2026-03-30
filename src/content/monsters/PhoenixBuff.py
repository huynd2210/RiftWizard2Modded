from Level import *

from CommonContent import *

import random




class PhoenixBuff(Buff):
	
	def on_init(self):
		self.color = Tags.Fire.color
		self.owner_triggers[EventOnDeath] = self.on_death
		self.name = "Phoenix Fire"
		self.radius = 5

	def get_tooltip(self):
		return "On death, deals 25 fire damage to all tiles within 5.  Friendly units are healed instead of damaged."

	def on_death(self, evt):

		for p in self.owner.level.get_points_in_ball(self.owner.x, self.owner.y, self.radius):
			unit = self.owner.level.get_unit_at(*p)
			if unit and not are_hostile(unit, self.owner):
				unit.deal_damage(-25, Tags.Heal, self)
			else:
				self.owner.level.deal_damage(p.x, p.y, 25, Tags.Fire, self)
	
	def can_threaten(self, x, y):
		return distance(self.owner, Point(x, y)) < self.radius


from .Phoenix import Phoenix
