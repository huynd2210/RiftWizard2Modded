from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class Iceball(Spell):

	def on_init(self):
		self.tags = [Tags.Sorcery, Tags.Ice]
		self.level = 2
		self.name = "Iceball"

		self.damage = 14
		self.duration = 3
		self.radius = 2

		self.range = 7

		self.max_charges = 8

		self.upgrades['cloud_combustion'] = (1, 3, "Cloud Combustion", "Gains +2 radius and x2 damage if cast on a Blizzard tile. The Blizzard tile is consumed.")
		self.upgrades['icecrush'] = (1, 4, "Ice Crush", "Units inside of the area of effect which are already frozen take physical damage before being refrozen.")
		self.upgrades['summon_faery'] = (4, 4, "Fae Ball", "Whenever you cast Iceball, summon 1 ice faery for every 4 enemies it damages.")


	def get_description(self):
		return ("Deals [{damage}_ice:ice] damage in a [{radius}_tile:radius] burst.\n"
				"Affected units in the area are [frozen] for [{duration}_turns:duration].").format(**self.fmt_dict())

	def cast(self, x, y):
		target = Point(x, y)

		enemies_dmged = 0

		bonus_radius = 0
		damage_multiplier = 1
		c = self.caster.level.tiles[x][y].cloud
		if c and (type(c) == BlizzardCloud) and self.get_stat('cloud_combustion'):
			bonus_radius = 2
			damage_multiplier = 2
			c.kill()

		for stage in Burst(self.caster.level, target, self.get_stat('radius') + bonus_radius):
			for point in stage:
				unit = self.caster.level.get_unit_at(point.x, point.y)
				damage = self.get_stat('damage')*damage_multiplier

				if self.get_stat('icecrush'):
					if unit and unit.has_buff(FrozenBuff):
						unit.deal_damage(damage, Tags.Physical, self)

				dmg_dealt = self.caster.level.deal_damage(point.x, point.y, damage, Tags.Ice, self)

				if unit:
					unit.apply_buff(FrozenBuff(), self.get_stat('duration'))

				if self.get_stat('summon_faery') and unit and are_hostile(self.caster, unit) and dmg_dealt:
					enemies_dmged += 1
					if enemies_dmged == 4:
						enemies_dmged = 0
						ice_faery = FairyIce()
						self.summon(ice_faery, Point(x, y))
			for i in range(3):
				yield

	def get_impacted_tiles(self, x, y):
		return [p for stage in Burst(self.caster.level, Point(x, y), self.get_stat('radius')) for p in stage]


