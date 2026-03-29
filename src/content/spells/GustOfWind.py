from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class GustOfWind(Spell):

	def on_init(self):
		self.name = "Gust of Wind"
		self.level = 2
		self.tags = [Tags.Nature, Tags.Sorcery]
		self.range = 7
		self.max_charges = 10
		self.angle = math.pi / 6
		self.damage = 14
		self.force = 3
		self.stats.append('force')
		self.duration = 3

		self.upgrades['duration'] = (2, 2, "Stun Duration")
		self.upgrades['range'] = (4, 4)
		self.upgrades['damage'] = (10, 3)
		self.upgrades['force'] = (3, 3)

	def get_description(self):
		return ("Push back units in a cone [{force}:range] tiles.\n"
				"If a unit collides with a wall, chasm, or another unit, it is [stunned] for [{duration}_turns:duration] and takes [{damage}_physical:physical] damage.\n"
				"Stationary enemise are unaffected.\n"
				"Stormclouds and webs in the area are destroyed.\n").format(**self.fmt_dict())
		

	def get_impacted_tiles(self, x, y):
		target = Point(x, y)
		burst = Burst(self.caster.level, self.caster, self.get_stat('range'), expand_diagonals=True, burst_cone_params=BurstConeParams(target, self.angle))
		return [p for stage in burst for p in stage if self.caster.level.can_see(self.caster.x, self.caster.y, p.x, p.y)]

	def blow(self, unit, start_loc):
		for p in self.caster.level.get_points_in_line(start_loc, unit, find_clear=True):
			self.caster.level.leap_effect(p.x, p.y, Tags.Nature.color, unit)
			yield

	def cast_instant(self, x, y):
		to_push = []
		for p in self.get_impacted_tiles(x, y):

			cloud = self.caster.level.tiles[p.x][p.y].cloud
			if cloud:
				cloud.kill()

			unit = self.caster.level.get_unit_at(p.x, p.y)
			if not unit:
				continue
			if unit == self.caster:
				continue
			if unit.stationary:
				continue
			
			to_push.append(unit)
		
		to_push.sort(key=lambda u: -distance(u, self.caster))
		for unit in to_push:
			start_loc = Point(unit.x, unit.y)
			self.owner.level.queue_spell(self.blow(unit, start_loc))
			result = push(unit, self.caster, self.get_stat('force'))
			if not result:
				unit.apply_buff(Stun(), self.get_stat('duration'))
				unit.deal_damage(self.get_stat('damage'), Tags.Physical, self)


