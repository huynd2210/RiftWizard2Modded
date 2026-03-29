from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class WaveOfDread(Spell):

	def on_init(self):
		self.name = "Wave of Dread"
		self.damage = 22
		self.max_charges = 4

		self.duration = 5


		self.tags = [Tags.Sorcery, Tags.Dark]
		self.level = 3

		self.range = 12
		self.angle = math.pi / 6.0

		self.upgrades['poison'] = (1, 4, "Wilting Wave", "Also deals [22_poison:poison] damage and poisons targets for [5_duration:duration] turns")
		self.upgrades['domination'] = (1, 5, "Wave of Tyranny", "If Wave of Dread deals 50 or more damage in total, regain a charge of Dominate")
		self.upgrades['fearfaces'] = (1, 6, "Fear Spirits", "On killing a unit, summon a Fearface at that point for [6_turns:minion_duration].")

	def get_description(self):
		return "Deals [{damage}_dark:dark] damage and applies [{duration}_turns:duration] of fear to units in a cone".format(**self.fmt_dict())

	def aoe(self, x, y):
		origin = get_cast_point(self.caster.x, self.caster.y, x, y)
		target = Point(x, y)
		return Burst(self.caster.level, 
				     Point(self.caster.x, self.caster.y), 
				     self.get_stat('range'), 
				     burst_cone_params=BurstConeParams(target, self.angle), 
				     ignore_walls=self.get_stat('melt_walls'))
		
	def cast(self, x, y):
		
		damage_dealt = 0

		for stage in self.aoe(x, y):
			for point in stage:

				if point.x == self.caster.x and point.y == self.caster.y:
					continue

				unit = self.caster.level.get_unit_at(point.x, point.y)

				damage_dealt +=	self.caster.level.deal_damage(point.x, point.y, self.get_stat('damage'), Tags.Dark, self)
				if self.get_stat('poison'):
					self.caster.level.deal_damage(point.x, point.y, self.get_stat('damage'), Tags.Poison, self)

				if unit:
					if unit.is_alive():
						unit.apply_buff(FearBuff(), self.get_stat('duration'))
						if self.get_stat('poison'):
							unit.apply_buff(Poison(), self.get_stat('duration'))

					if not unit.is_alive() and self.get_stat('fearfaces'):
						fearface = Fearface()
						fearface.turns_to_death = self.get_stat('minion_duration', base=6)
						apply_minion_bonuses(self, fearface)
						self.summon(fearface, target=point)


			yield

		if self.get_stat('domination') and damage_dealt >= 50:
			spell = self.owner.get_spell(Dominate)
			if spell:
				spell.refund_charges(1)

	def get_impacted_tiles(self, x, y):
		return [p for stage in self.aoe(x, y) for p in stage]

from .Dominate import Dominate

