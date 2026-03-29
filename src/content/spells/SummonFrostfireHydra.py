from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class SummonFrostfireHydra(Spell):

	def on_init(self):
		self.name = "Frostfire Hydra"
		
		self.tags = [Tags.Ice, Tags.Fire, Tags.Dragon, Tags.Conjuration]
		self.level = 3
		self.max_charges = 7

		self.minion_range = 9
		self.minion_damage = 7
		self.minion_health = 16
		self.minion_duration = 15

		self.add_upgrade(HydraReclamationUpgrade())
		self.upgrades['crystal_eyes'] = (1, 4, "Crystal Eyes Hydra", "50% of damage dealt by Frostfire Hydra is redealt as Arcane damage.")
		self.upgrades['freezing'] = (1, 6, "Freezing Ice", "Frostfire Hydra's Ice beam freezes units for 2 turns.")

		self.must_target_walkable = True
		self.must_target_empty = True

	def get_description(self):
		return ("Summon a frostfire hydra.\n"
				"The hydra has [{minion_health}_HP:minion_health], and is stationary.\n"
				"The hydra has a beam attack which deals [{minion_damage}_fire:fire] damage with a [{minion_range}_tile:minion_range] range.\n"
				"The hydra has a beam attack which deals [{minion_damage}_ice:ice] damage with a [{minion_range}_tile:minion_range] range.\n"
				"The hydra vanishes after [{minion_duration}_turns:minion_duration].").format(**self.fmt_dict())

	def hydra(self):
		unit = Unit()
		unit.max_hp = self.get_stat('minion_health')

		unit.name = "Frostfire Hydra"
		unit.asset_name = 'fire_and_ice_hydra'

		fire = SimpleRangedAttack(damage=self.get_stat('minion_damage'), range=self.get_stat('minion_range'), damage_type=Tags.Fire, beam=True)
		fire.name = "Fire"
		fire.cool_down = 2

		ice = SimpleRangedAttack(damage=self.get_stat('minion_damage'), range=self.get_stat('minion_range'), damage_type=Tags.Ice, beam=True)
		ice.name = "Ice"
		ice.cool_down = 2
		if self.get_stat('freezing'):
			ice.buff = FrozenBuff
			ice.buff_duration = 2

		unit.stationary = True
		unit.spells = [ice, fire]

		unit.resists[Tags.Fire] = 100
		unit.resists[Tags.Ice] = 100

		unit.turns_to_death = self.get_stat('minion_duration')

		unit.tags = [Tags.Fire, Tags.Ice, Tags.Dragon]
		if self.get_stat('crystal_eyes'):
			unit.name = "Crystal Eyes Frostfire Hydra"
			unit.asset_name = "fire_and_ice_hydra_crystal_eyes"
			unit.apply_buff(CrystalEyesBuff())
			unit.tags.append(Tags.Arcane)

		return unit

	def cast_instant(self, x, y):
		unit = self.hydra()
		self.summon(unit, Point(x, y))

	def get_extra_examine_tooltips(self):
		return [self.hydra()] + self.spell_upgrades

from .CrystalEyesBuff import CrystalEyesBuff
from .HydraReclamationUpgrade import HydraReclamationUpgrade

