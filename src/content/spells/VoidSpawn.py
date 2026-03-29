from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class VoidSpawn(Spell):

	def on_init(self):

		self.name = "Void Spawning"
		self.max_charges = 10
		self.tags = [Tags.Arcane, Tags.Conjuration]
		self.level = 2

		self.minion_duration = 10

		self.upgrades['minion_duration'] = 10
		self.upgrades['requires_los'] = -1

	def get_description(self):
		return "Summon a void spawner for 10 turns.  The void spawner is a stationary arcane creature that summons void bombers."

	def get_impacted_tiles(self, x, y):
		targets = self.caster.level.get_tiles_in_ball(x, y, 1.5)
		targets = set(t for t in targets if t.can_walk and not t.unit)
		return targets

	def cast_instant(self, x, y):

		voidspawner = VoidSpawner()
		voidspawner.team = self.caster.team
		voidspawner.turns_to_death = self.get_stat('minion_duration')
		self.summon(voidspawner, Point(x, y))


