from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class IdolOfBurningHunger(Spell):

	def on_init(self):
		self.name = "Burning Idol"
		self.tags = [Tags.Fire, Tags.Conjuration, Tags.Metallic, Tags.Dark]
		self.level = 4
		self.max_charges = 2
		self.radius = 4

		titan = Idol()
		self.damage = 20
		self.must_target_empty = True
		
		self.upgrades['bone_explosion'] = (1, 3, "Bone Explosion", "Also deals [physical:physical] damage equal to half of the sacrificed unit's hp to all units within 4 tiles of the sacrificed unit.")
		self.upgrades['archon_beam'] = (1, 3, "Archon Beam", "Shoots lightning along the path to the sacrificed unit, damaging enemies and shielding allies")

	def get_impacted_tiles(self, x, y):
		# dont show radius
		return [Point(x, y)]

	def get_description(self):
		return ("Summons an Idol of Burning Sacrifice.\n"
			    "Each turn the idol consumes its lowest HP ally, dealing fire damage to enemies near the sacrificed unit.\n"
			    "The Idol and the wizard are both legal sacrifices.\n")

	def make_idol(self):
		unit = Idol()
		unit.name = "Idol of Burning Sacrifice"
		unit.asset_name = 'fiery_vengeance_idol'
		unit.buffs.append(BurningHungerBuff(self))
		return unit

	def cast_instant(self, x, y):
		unit = self.make_idol()
		apply_minion_bonuses(self, unit)
		self.summon(unit, target=Point(x, y))

	def get_extra_examine_tooltips(self):
		return [self.make_idol()] + self.spell_upgrades

from .BurningHungerBuff import BurningHungerBuff

