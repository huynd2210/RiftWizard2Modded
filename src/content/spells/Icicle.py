from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class Icicle(Spell):

	def on_init(self):

		self.name = "Icicle"

		self.tags = [Tags.Ice, Tags.Sorcery]

		self.radius = 1
		self.damage = 6
		self.level = 1

		self.range = 9

		self.max_charges = 22

		self.upgrades['freezing'] = (1, 2, "Freezing", "Freeze the main target for 2 turns")
		self.upgrades['ice_spear'] = (1, 2, "Ice Spear", "Deals physical damage to all units in a beam to the main target")
		self.add_upgrade(IcicleHarvest())

	def get_description(self):
		return ("Deal [{damage}_physical:physical] damage to the target.\n"
				"Then, deal [{damage}_ice:ice] to the target and a [{radius}_tile:radius] area around it.\n"
				"If cast on a chasm tile, creates a floor tile.").format(**self.fmt_dict())

	def cast(self, x, y):

		if self.get_stat('ice_spear'):
			for p in self.caster.level.get_points_in_line(self.caster, Point(x, y), find_clear=True)[1:-1]:
				self.caster.level.projectile_effect(p.x, p.y, proj_name='ice_bolt', proj_origin=self.caster, proj_dest=Point(x, y))
				yield

				u = self.caster.level.get_unit_at(p.x, p.y)
				if u:
					u.deal_damage(self.get_stat('damage'), Tags.Physical, self)

		else:
			for p in self.caster.level.get_points_in_line(self.caster, Point(x, y), find_clear=True)[1:-1]:
				self.caster.level.show_effect(p.x, p.y, Tags.Physical, minor=True)

		self.caster.level.deal_damage(x, y, self.get_stat('damage'), Tags.Physical, self)
		unit = self.caster.level.get_unit_at(x, y)

		if unit and self.get_stat('freezing'):
			unit.apply_buff(FrozenBuff(), 2 + self.get_stat('duration'))

		yield

		for stage in Burst(self.caster.level, Point(x, y), self.get_stat('radius')):
			for p in stage:
				self.caster.level.deal_damage(p.x, p.y, self.get_stat('damage'), Tags.Ice, self)
			yield

		if self.owner.level.tiles[x][y].is_chasm:
			self.owner.level.make_floor(x, y)

	def get_impacted_tiles(self, x, y):

		points = [p for stage in Burst(self.caster.level, Point(x, y), self.get_stat('radius')) for p in stage]
		if self.get_stat('ice_spear'):
			beam = [p for p in self.caster.level.get_points_in_line(self.caster, Point(x, y))[1:-1]]
			points.extend(beam)

		return points

from .Freeze import Freeze
from .IcicleHarvest import IcicleHarvest

