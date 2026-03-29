from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class Bonespear(Spell):

	def on_init(self):

		self.name = "Bone Spear"
		self.tags = [Tags.Sorcery, Tags.Blood]
		self.hp_cost = 5

		self.range = 8
		self.damage = 16

		self.level = 2

		self.duration = 3

		self.radius = 3

		self.upgrades['fire'] = (1, 4, "Infernal Spear", "Bone Spear also deals [fire] damage.")
		self.upgrades['toxic'] = (1, 4, "Toxic Spear", "Whenever the spear kills a unit, up to 3 enemy units within a [3_tile:radius] radius take [16_poison:poison] damage.")
		self.upgrades['stun'] = (1, 3, "Stun Spear", "Bone Spear applies stun for 3 turns")

		self.cast_on_walls = True

	def get_impacted_tiles(self, x, y):
		return self.owner.level.get_points_in_line(self.caster, Point(x, y))

	def get_description(self):
		return ("Deals [{damage}_physical:physical] damage to all units in a line.\nThis spell can target and destroy a wall tile.").format(**self.fmt_dict())

	def cast(self, x, y):

		for p in self.caster.level.get_points_in_line(self.caster, Point(x, y))[1:]:
			self.caster.level.projectile_effect(p.x, p.y, proj_name='silver_spear', proj_origin=self.caster, proj_dest=Point(x, y))
			unit = self.caster.level.get_unit_at(p.x, p.y)
			if unit:
				unit.deal_damage(self.get_stat('damage'), Tags.Physical, self)
				if self.get_stat('fire'):
					unit.deal_damage(self.get_stat('damage'), Tags.Fire, self)
				if self.get_stat('stun'):
					unit.apply_buff(Stun(), self.get_stat('duration'))
				if self.get_stat('toxic') and not unit.is_alive():
					candidates = [u for u in self.owner.level.get_units_in_ball(unit, self.get_stat('radius')) if are_hostile(u, self.caster)]
					random.shuffle(candidates)
					for c in candidates[:3]:
						for p in self.owner.level.get_points_in_line(unit, c)[1:-1]:
							self.owner.level.show_effect(p.x, p.y, Tags.Poison, minor=True)
						c.deal_damage(self.get_stat('damage'), Tags.Poison, self)
			
			yield

		if self.owner.level.tiles[x][y].is_wall():
			self.owner.level.make_floor(x, y)
			self.owner.level.show_effect(x, y, Tags.Physical)


