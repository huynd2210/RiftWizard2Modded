from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class ParticleStormUpgrade(Upgrade):

	def __init__(self, spell):
		Upgrade.__init__(self)
		self.spell = spell

	def on_init(self):
		self.level = 3
		self.name = "Particle Storm"
		self.description = "Clouds summoned by Lightning Storm deal [3_arcane:arcane] damage every turn."

		self.cloud_groups = []

	def on_advance(self):
		for cloud_group in self.cloud_groups:
			for c in cloud_group:
				if not self.owner.level.tiles[cloud_group[0].x][cloud_group[0].y].cloud:
					cloud_group.remove(c)
					continue
				self.owner.level.deal_damage(c.x, c.y, self.spell.get_stat('damage', base=3), Tags.Arcane, self.spell)


