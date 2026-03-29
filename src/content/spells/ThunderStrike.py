from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class ThunderStrike(Spell):

	def on_init(self):
		self.range = 11
		self.max_charges = 9
		self.name = "Thunder Strike"
		self.damage = 24
		self.damage_type = Tags.Lightning
		self.radius = 2
		self.duration = 3
		
		self.tags = [Tags.Lightning, Tags.Sorcery]
		self.level = 2

		self.storm_power = 0
		self.upgrades['requires_los'] = (-1, 3, "Blindcasting", "Thunderstrike can be cast without line of sight")
		self.upgrades['storm_power'] = (1, 3, "Storm Power", "Charge cost is refunded if the target tile already has a thunder storm.")
		self.upgrades['heaven_strike'] = (1, 3, "Heaven Strike", "Thunder Strike also deals holy damage")

	def get_description(self):
		return ("Deal [{damage}_lightning:lightning] damage to the target.\n"
				"Stun all enemies in a [{radius}_tile:radius] burst around the target.").format(**self.fmt_dict())

	def cast(self, x, y):

		self.owner.level.show_beam(self.caster, Point(x, y), Tags.Lightning)

		in_cloud = isinstance(self.caster.level.tiles[x][y].cloud, StormCloud)
		radius = self.get_stat('radius')
		damage = self.get_stat('damage')

		if in_cloud and self.get_stat('storm_power'):
			self.refund_charges(1)

		self.caster.level.deal_damage(x, y, damage, self.damage_type, self)
		yield

		if self.get_stat('heaven_strike'):
			for i in range(3):
				yield

			self.caster.level.deal_damage(x, y, damage, Tags.Holy, self)

		for stage in Burst(self.caster.level, Point(x, y), radius):
			for point in stage:

				self.caster.level.show_effect(point.x, point.y, Tags.Thunderstrike)
				cur_target = self.caster.level.get_unit_at(point.x, point.y)
				if cur_target and self.caster.level.are_hostile(cur_target, self.caster):
					cur_target.apply_buff(Stun(), self.get_stat('duration'))
			yield

	def get_impacted_tiles(self, x, y):
		radius = self.get_stat('radius')

		return [p for stage in Burst(self.caster.level, Point(x, y), radius) for p in stage]


