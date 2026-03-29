from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class PoisonSting(Spell):

	def on_init(self):
		self.name = "Poison Sting"
		self.tags = [Tags.Sorcery, Tags.Nature]
		self.max_charges = 20
		self.duration = 30
		self.damage = 9
		self.range = 12
		self.level = 1

		self.upgrades['antigen'] = (1, 2, "Acidity", "Damaged targets lose all poison resist")
		self.upgrades['webs'] = (1, 2, "Silk Shot", "Stuns target and spawns webs along a line to the target.  Webs stun enemy units that enter them for 2 turns.")
		self.upgrades['barrage'] = (1, 4, "Stinger Barrage", "Hits every poisoned enemy in a radius of 3 of the main target.")

	def get_impacted_tiles(self, x, y):
		if self.get_stat('webs'):
			for p in self.caster.level.get_points_in_line(self.caster, Point(x, y), find_clear=True)[1:-1]:
				yield p
		if self.get_stat('barrage'):
			for u in self.caster.level.get_units_in_ball(Point(x, y), self.get_stat('radius', base=3)):
				if u.has_buff(Poison) and are_hostile(self.caster, u):
					yield u
		yield Point(x, y)

	def cast(self, x, y):
		unit = self.caster.level.get_unit_at(x, y)

		for p in self.caster.level.get_points_in_line(self.caster, Point(x, y), find_clear=True)[1:-1]:
			self.caster.level.show_effect(p.x, p.y, Tags.Poison, minor=True)
			if self.get_stat('webs'):
				unit = self.caster.level.get_unit_at(p.x, p.y)
				if unit:
					unit.apply_buff(Stun(), 2)
				else:
					web = SpiderWeb()
					web.owner = self.caster
					self.owner.level.add_obj(web, p.x, p.y)

		yield
		damage = self.caster.level.deal_damage(x, y, self.get_stat('damage'), Tags.Physical, self)

		unit = self.caster.level.get_unit_at(x, y)
		if unit and damage and self.get_stat('antigen'):
			unit.apply_buff(Acidified())
		
		if unit and unit.resists[Tags.Poison] < 100:
			unit.apply_buff(Poison(), self.get_stat('duration'))
			yield
		
		if unit and self.get_stat('webs'):
			unit.apply_buff(Stun(), self.get_stat('duration', base=2))

		if self.get_stat('barrage'):
			elligible_units = [u for u in self.caster.level.get_units_in_ball(Point(x, y), self.get_stat('radius', base=3)) if u.has_buff(Poison) and are_hostile(self.caster, u)]
			for u in elligible_units:
				
				for point in self.caster.level.get_points_in_line(self.caster, u):
					self.caster.level.show_effect(point.x, point.y, Tags.Poison, minor=True)

				u.deal_damage(self.get_stat('damage'), Tags.Physical, self)

				if u.is_alive() and u.resists[Tags.Poison] < 100:
					u.apply_buff(Poison(), self.get_stat('duration'))
				
				yield

	def get_description(self):
		return ("Deal [{damage}_physical:physical] damage to target unit.\n"
				"That unit is [poisoned] for [{duration}_turns:duration].\n"
				+ text.poison_desc).format(**self.fmt_dict())


