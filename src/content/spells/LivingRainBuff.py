from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class LivingRainBuff(Upgrade):

	def on_init(self):
		self.name = "Living Rain"
		self.level = 5
		self.description = "Each turn, summon a water elemental from Rain Cloud you control."

	def on_advance(self):
		eligible_clouds = [t.cloud for t in self.owner.level.iter_tiles() if t.cloud
								 and isinstance(t.cloud, RainCloud)
								 and t.cloud.owner == self.owner]
		if not eligible_clouds:
			return

		target = random.choice(eligible_clouds)

		unit = WaterElemental()
		apply_minion_bonuses(self.owner.get_spell(RainStormSpell), unit)
		self.summon(unit, target=target)

from .RainStormSpell import RainStormSpell

