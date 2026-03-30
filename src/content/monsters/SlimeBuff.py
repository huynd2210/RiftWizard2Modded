from Level import *

from CommonContent import *

import random


class SlimeBuff(Buff):

	def __init__(self, spawner, name='slimes'):
		Buff.__init__(self)
		self.description = "50%% chance to gain 1 hp and 1 max hp per turn.  Upon reaching double max HP, splits into 2 %s." % name
		self.name = "Slime Growth"
		self.color = Tags.Slime.color
		self.spawner = spawner
		self.spawner_name = name

	def on_applied(self, owner):
		self.start_hp = self.owner.max_hp
		self.to_split = self.start_hp * 2
		self.growth = self.start_hp // 10
		self.description = "50%% chance to gain %d hp and max hp per turn.  Upon reaching %d HP, splits into 2 %s." % (self.growth, self.to_split, self.spawner_name)
		

	def on_advance(self):
		if random.random() < .5:
			return

		if self.owner.cur_hp == self.owner.max_hp:
			self.owner.max_hp += self.growth
		self.owner.deal_damage(-self.growth, Tags.Heal, self)
		if self.owner.cur_hp >= self.to_split:

			p = self.owner.level.get_summon_point(self.owner.x, self.owner.y)
			if p:
				self.owner.max_hp //= 2
				self.owner.cur_hp //= 2
				unit = self.spawner()
				unit.team = self.owner.team
				self.owner.level.add_obj(unit, p.x, p.y)
