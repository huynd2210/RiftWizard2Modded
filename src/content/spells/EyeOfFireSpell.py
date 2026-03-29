from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class EyeOfFireSpell(Spell):

	def on_init(self):
		self.range = 0
		self.max_charges = 4
		self.name = "Eye of Fire"
		self.damage = 15
		self.element = Tags.Fire
		self.duration = 30
		self.shot_cooldown = 3
		
		self.stats.append('shot_cooldown')
		
		self.upgrades['replace_cast'] = (1, 5, "Eye of Fireballs", "Eye of Fire casts your fireball spell")
		self.upgrades['summon_eyeball'] = (1, 2, "Fiery Onlooker", "Eye of fire summons a Flaming Eyeball on expiration")
		self.upgrades['cascade'] = (1, 3, "Eye of Conflagration", "Whenever eye of fire kills an enemy, it fires again")

		self.tags = [Tags.Fire, Tags.Enchantment, Tags.Eye]
		self.level = 2

	def cast_instant(self, x, y):
		buff = FireEyeBuff(self.get_stat('damage'), self.get_stat('shot_cooldown'), self)
		buff.element = self.element
		self.caster.apply_buff(buff, self.get_stat('duration'))

	def get_extra_examine_tooltips(self):
		return [self.spell_upgrades[0], self.spell_upgrades[1], FlamingEye(), self.spell_upgrades[2]]

	def get_description(self):
		return ("Every [{shot_cooldown}_turns:shot_cooldown], deals [{damage}_fire:fire] damage to a random enemy unit in line of sight.\n"
				"Lasts [{duration}_turns:duration].").format(**self.fmt_dict())

from .FireEyeBuff import FireEyeBuff

