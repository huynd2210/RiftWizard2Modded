from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class FlamingSwordSwing(Spell):

	def __init__(self, parent_spell):
		self.parent_spell = parent_spell
		Spell.__init__(self)

	def on_init(self):
		self.name = "Flaming Arc"
		self.description = "Swing your flaming sword"
		self.range = 1.5
		self.melee = True
		self.can_target_self = False
		self.max_charges = 50

	def get_impacted_tiles(self, x, y):
		ball = self.caster.level.get_points_in_ball(x, y, 1)
		aoe = [p for p in ball if 1 <= distance(p, self.caster, diag=True) < 2]
		return aoe

	def cast(self, x, y):
		for p in self.get_impacted_tiles(x, y):
			for dtype in [Tags.Fire, Tags.Holy]:
				self.caster.level.deal_damage(p.x, p.y, self.parent_spell.get_stat('damage'), dtype, self)
				yield


