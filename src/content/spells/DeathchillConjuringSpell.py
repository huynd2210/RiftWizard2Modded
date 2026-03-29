from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class DeathchillConjuringSpell(Spell):

	def on_init(self):
		self.name = "Deathchill Gate"
		self.tags = [Tags.Dark, Tags.Ice, Tags.Conjuration, Tags.Enchantment]
		self.level = 4
		self.max_charges = 2
		self.duration = 15
		self.range = 0


		example = DeathchillChimera()
		
		self.minion_damage = example.spells[0].damage
		self.minion_health = example.max_hp
		self.minion_range = example.spells[0].range

		self.upgrades['duration'] = (3, 2)
		self.upgrades['max_charges'] = (2, 3)

	def get_description(self):
		return ("For [{duration}_turns:duration], whenever you deal 25 [dark] and 25 [ice] damage, summon a deathchill chimera.\n"
				"Deathchill chimera have [{minion_health}_HP:minion_health].\n"
				"Deathchill chimera have ranged [dark] and [ice] attacks, each dealing [{minion_damage}_damage:damage] with a range of [{minion_range}_tiles:range].\n"
				"Deathchill chimera are 75% resistant to [ice] and [dark] damage, can fly, and split into a Death Snake and an Ice Lion on death."
			).format(**self.fmt_dict())

	def cast_instant(self, x, y):
		self.owner.apply_buff(DeathchillConjuringBuff(self), self.get_stat('duration'))

from .DeathchillConjuringBuff import DeathchillConjuringBuff

