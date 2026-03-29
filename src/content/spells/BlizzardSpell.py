from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class BlizzardSpell(Spell):

	def on_init(self):

		self.name = "Blizzard"

		self.tags = [Tags.Enchantment, Tags.Ice, Tags.Nature]
		self.level = 4
		self.max_charges = 4

		self.range = 9
		self.radius = 4

		self.damage = 5
		self.duration = 5

		self.upgrades['freezing'] = (1, 3, "Flash Freeze", "Freeze all units in affected tiles for 2 turns.")
		self.add_upgrade(IcePhoenixRecharge())
		self.upgrades['cast_icicle'] = (1, 4, "Hailstorm", "Each Blizzard has a 25% chance to cast your Icicle spell each turn.")

	def get_description(self):
		return ("Create a blizzard with a [{radius}_tile:radius] radius.\n" +
				"Each turn, units in the blizzard take [{damage}_ice:ice] damage, and have a 50% chance to be [frozen].\n" +
				text.frozen_desc +
				"The blizzard lasts [{duration}_turns:duration].").format(**self.fmt_dict())

	def cast(self, x, y):

		for stage in Burst(self.caster.level, Point(x, y), self.get_stat('radius')):
			for p in stage:

				if self.get_stat('stormshaping'):
					unit = self.owner.level.get_unit_at(p.x, p.y)
					if unit and not are_hostile(unit, self.caster):
						continue

				unit = self.caster.level.get_unit_at(p.x, p.y)
				if unit and self.get_stat('freezing'):
					unit.apply_buff(FrozenBuff(), 2)

				cloud = BlizzardCloud(self.caster)
				cloud.duration = self.get_stat('duration')
				cloud.damage = self.get_stat('damage')
				cloud.source = self
				if self.get_stat('cast_icicle'):
					cloud.spellcast = Icicle

				yield self.caster.level.add_obj(cloud, p.x, p.y)

	def get_impacted_tiles(self, x, y):
		return [p for stage in Burst(self.caster.level, Point(x, y), self.get_stat('radius')) for p in stage]

from .Freeze import Freeze
from .IcePhoenixRecharge import IcePhoenixRecharge
from .Icicle import Icicle

