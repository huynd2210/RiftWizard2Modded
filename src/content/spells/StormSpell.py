from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class StormSpell(Spell):

	def on_init(self):
		self.max_charges = 4
		self.name = "Lightning Storm"
		self.duration = 10
		self.range = 9
		self.radius = 4
		self.damage = 12
		self.strikechance = 50

		self.add_upgrade(ParticleStormUpgrade(self))
		self.add_upgrade(LightningStarUpgrade(self))
		self.add_upgrade(SpiritHarvestUpgrade(self))
		self.tags = [Tags.Lightning, Tags.Nature, Tags.Enchantment]
		self.level = 4

		self.stats.append('strikechance')

	def cast(self, x, y):

		cloud_group = []
		for stage in Burst(self.caster.level, Point(x, y), self.get_stat('radius')):
			for p in stage:
				cloud = StormCloud(self.caster)
				cloud.duration = self.get_stat('duration')
				cloud.damage = self.get_stat('damage')
				cloud.strikechance = self.get_stat('strikechance') / 100.0
				cloud.source = self
				cloud_group.append(cloud)
				yield self.caster.level.add_obj(cloud, p.x, p.y)

		if self.caster.has_buff(LightningStarUpgrade):
			self.caster.get_buff(LightningStarUpgrade).cloud_groups.append(cloud_group)
		if self.caster.has_buff(ParticleStormUpgrade):
			self.caster.get_buff(ParticleStormUpgrade).cloud_groups.append(cloud_group)

	def get_impacted_tiles(self, x, y):
		return [p for stage in Burst(self.caster.level, Point(x, y), self.get_stat('radius')) for p in stage]

	def get_description(self):
		return ("Create a thunderstorm with a [{radius}_tile:radius] radius.\n"
				"Each turn, each tile in the storm has a [{strikechance}%_chance:strikechance] of taking [{damage}_lightning:lightning] damage.\n"
				"The storm lasts for [{duration}_turns:duration].").format(**self.fmt_dict())

from .LightningStarUpgrade import LightningStarUpgrade
from .ParticleStormUpgrade import ParticleStormUpgrade
from .SpiritHarvestUpgrade import SpiritHarvestUpgrade

