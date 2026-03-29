from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class EyeOfRageSpell(Spell):

	def on_init(self):
		self.range = 0
		self.max_charges = 4
		self.name = "Eye of Rage"
		self.duration = 20
		self.shot_cooldown = 3
		self.stats.append('shot_cooldown')

		self.berserk_duration = 2
		self.stats.append('berserk_duration')

		self.upgrades['lycanthrophy'] = (1, 5, "Lycanthropy", "When Eye of Rage targets a [living] unit with 25 or less HP, that unit is instantly killed and raised as friendly Werewolf.  That Werewolf is berserked for 14 turns.")
		self.upgrades['connected_group'] = (1, 5, "Infectious Rage", "Eye of Rage targets a connected group")
		self.upgrades['fiery_aura'] = (1, 5, "Burning Rage", "Targeted units gain a fiery aura that damages nearby units.")

		self.tags = [Tags.Nature, Tags.Enchantment, Tags.Eye]
		self.level = 2

	def cast_instant(self, x, y):
		buff = RageEyeBuff(self.get_stat('shot_cooldown'), self.get_stat('berserk_duration'), self)
		self.caster.apply_buff(buff, self.get_stat('duration'))

	def get_description(self):
		return ("Every [{shot_cooldown}_turns:shot_cooldown], inflict [berserk] on a random enemy unit in line of sight for [{berserk_duration}_turns:berserk].\n"
				"Lasts [{duration}_turns:duration].").format(**self.fmt_dict())

from .RageEyeBuff import RageEyeBuff

