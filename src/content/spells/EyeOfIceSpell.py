from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class EyeOfIceSpell(Spell):

	def on_init(self):
		self.range = 0
		self.max_charges = 4
		self.name = "Eye of Ice"
		self.damage = 15
		self.element = Tags.Ice
		self.duration = 30
		self.shot_cooldown = 3
		
		self.replacement_spell = Iceball

		self.stats.append('shot_cooldown')
		
		self.upgrades['summon_eyeball'] = (1, 2, "Frosty Onlooker", "Summons a Frosty Eyeball when the buff runs out.")
		self.upgrades['freezing'] = (1, 3, "Eye of Freezing", "Freezes target for 3 turns.")
		self.upgrades['replace_cast'] = (1, 6, "Eye of Iceballs", "Eye of Ice casts your Iceball spell.")

		self.tags = [Tags.Ice, Tags.Enchantment, Tags.Eye]
		self.level = 2

	def cast_instant(self, x, y):
		buff = IceEyeBuff(self.get_stat('damage'), self.get_stat('shot_cooldown'), self)
		buff.element = self.element
		self.caster.apply_buff(buff, self.get_stat('duration'))

	def get_extra_examine_tooltips(self):
		return [self.spell_upgrades[0], FrostEye(), self.spell_upgrades[1], self.spell_upgrades[2]]

	def get_description(self):
		return ("Every [{shot_cooldown}_turns:shot_cooldown], deals [{damage}_ice:ice] damage to a random enemy unit in line of sight.\n"
				"Lasts [{duration}_turns:duration].").format(**self.fmt_dict())

from .Iceball import Iceball
from .IceEyeBuff import IceEyeBuff

