from Level import *

from CommonContent import *

import random


class LifeDrain(Spell):

	def on_init(self):
		self.name = "Life Drain"
		self.mana_cost = 10
		self.range = 4
		self.damage = 7
		self.damage_type = Tags.Dark

	def cast(self, x, y):
		damage = self.caster.level.deal_damage(x, y, self.damage, Tags.Dark, self)
		yield

		start = Point(self.caster.x, self.caster.y)
		target = Point(x, y)

		for point in Bolt(self.caster.level, target, start):
			# TODO- make a flash using something other than deal_damag, selfe
			self.caster.level.deal_damage(point.x, point.y, 0, Tags.Dark, self)
			yield

		self.caster.level.deal_damage(self.caster.x, self.caster.y, -damage, Tags.Heal, self)
		yield

	def get_description(self):
		return "Heals caster for damage dealt"
