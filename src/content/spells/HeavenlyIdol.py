from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class HeavenlyIdol(Spell):

	def on_init(self):

		self.name = "Heavenly Idol"
		
		self.level = 5
		self.tags = [Tags.Holy, Tags.Lightning, Tags.Conjuration]
		self.max_charges = 4

		self.minion_health = 35
		self.shields = 2
		self.fire_gaze = 0
		self.heal = 1
		self.minion_duration = 15

		self.upgrades['fire_gaze'] = (1, 4, "Fire Gaze", "The Idol gains a fire beam attack")
		self.upgrades['shield_gaze'] = (1, 4, "Shield Gaze", "The Idol gains a single-target +4 SH ability, which sets the SH of a unit with less than 4 SH to 4 SH.")
		self.upgrades['immortality'] = (1, 6, "Bastion of Immortality", "Casts your Suspend Mortality on summoned ally units with a 5 turn cooldown")

		self.must_target_walkable = True
		self.must_target_empty = True

	def get_description(self):
		return ("Summon an Idol of Beauty.\n"
				"The idol has [{minion_health}_HP:minion_health], [{shields}_SH:shields], and is stationary.\n"
				"The idol has a passive aura which affects all units in line of sight of the idol each turn.\n"
				"Affected allies are healed for [{heal}_HP:heal].\n"
				"Affected enemies take [1_holy:holy] damage.\n"
				"Affected [undead] and [demon] units take an additional [1_lightning:lightning] damage.\n"
				"The idol vanishes after [{minion_duration}_turns:minion_duration].").format(**self.fmt_dict())

	def make_idol(self):
		idol = Unit()
		idol.sprite.char = 'I'
		idol.sprite.color = Tags.Construct.color
		idol.asset_name = "idol"
		idol.name = "Idol of Beauty"
		idol.asset_name = "heavenly_idol"

		idol.max_hp = self.get_stat('minion_health')
		idol.shields = self.get_stat('shields')
		idol.stationary = True

		idol.resists[Tags.Physical] = 75
		
		idol.tags = [Tags.Construct, Tags.Holy]

		idol.buffs.append(BeautyIdolBuff(self))
		idol.turns_to_death = self.get_stat('minion_duration')
		return idol		

	def cast_instant(self, x, y):

		idol = self.make_idol()
		if self.get_stat('immortality'):
			grant_minion_spell(BestowImmortality, idol, self.caster, cool_down=5)
		if self.get_stat('shield_gaze'):
			gaze = HeavenlyIdolShieldGazeSpell()
			idol.spells.append(gaze)
		if self.get_stat("fire_gaze"):
			gaze = SimpleRangedAttack(damage=8, range=10, beam=True, damage_type=Tags.Fire)
			gaze.name = "Fiery Gaze"
			idol.spells.append(gaze)

		self.summon(idol, Point(x, y))

	def get_extra_examine_tooltips(self):
		return [self.make_idol()] + self.spell_upgrades

from .BeautyIdolBuff import BeautyIdolBuff
from .BestowImmortality import BestowImmortality
from .HeavenlyIdolShieldGazeSpell import HeavenlyIdolShieldGazeSpell

