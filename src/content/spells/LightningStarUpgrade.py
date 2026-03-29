from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class LightningStarUpgrade(Upgrade):

	def __init__(self, spell):
		Upgrade.__init__(self)
		self.spell = spell

	def on_init(self):
		self.level = 3
		self.name = "Lightning Star"
		self.description = "Each turn, deal damage in a beam along 3 random lightning clouds, twice."
		
		self.cloud_groups = []

	def _fire_beams_between(self, chosen_clouds):
		for i in range(len(chosen_clouds)):
			start_cloud = chosen_clouds[i]
			end_cloud = chosen_clouds[(i + 1) % len(chosen_clouds)]
			for p in self.owner.level.get_points_in_line(start_cloud, end_cloud):
				if self.owner.level.tiles[p.x][p.y].can_walk:
					self.owner.level.deal_damage(p.x, p.y, self.spell.get_stat('damage'), Tags.Lightning, self.spell)

	def _process_cloud_group(self, cloud_group):
		for _ in range(2):
			random.shuffle(cloud_group)
			chosen_clouds = cloud_group[:3]
			self._fire_beams_between(chosen_clouds)

	def on_advance(self):
		for cloud_group in list(self.cloud_groups):
			if not self.owner.level.tiles[cloud_group[0].x][cloud_group[0].y].cloud:
				self.cloud_groups.remove(cloud_group)
				continue
			self._process_cloud_group(cloud_group)


