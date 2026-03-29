from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class RainStormSpell(Spell):

	def on_init(self):
		self.name = "Rain Storm"
		self.tags = [Tags.Nature, Tags.Enchantment]
		self.level = 2

		self.duration = 10
		self.radius = 6
		self.range = 10

		self.max_charges = 9

		self.upgrades['poison'] = (1, 5, "Acid Rain", "The rainclouds deal [9_poison:poison] damage each turn")
		self.upgrades['healing'] = (1, 4, "Healing Rain", "Allies are healed for 7 hp per turn while they are in the rainclouds")
		self.add_upgrade(LivingRainBuff())


	def get_description(self):
		return ("Creates a Rain Storm.  Units caught within are Soaked, lowering their [ice] and [lightning] resistances.")

	def get_extra_examine_tooltips(self):
		return [self.spell_upgrades[0], self.spell_upgrades[1], self.spell_upgrades[2], WaterElemental()]

	def get_impacted_tiles(self, x, y):
		for stage in Burst(self.caster.level, Point(x, y), self.get_stat('radius')):
			for point in stage:
				yield point
		
	def cast(self, x, y):
		for stage in Burst(self.caster.level, Point(x, y), self.get_stat('radius')):
			for point in stage:
				cloud = RainCloud(self.caster, spell=self)
				cloud.duration = self.get_stat('duration')
				self.owner.level.add_obj(cloud, point.x, point.y)
			yield

from .LivingRainBuff import LivingRainBuff

