from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class SummonKnights(Spell):

	def on_init(self):
		self.name = "Knightly Oath"
		self.level = 6
		self.tags = [Tags.Conjuration, Tags.Holy]

		self.minion_health = 90

		self.max_charges = 2
		self.minion_damage = 7
		
		self.range = 0
		
		# Purely for shrine bonuses
		self.minion_range = 3

		self.upgrades['void_court'] = (1, 4, "Void Court", "Summon only void knights.  Summon a void champion as well.", "court")
		self.upgrades['storm_court'] = (1, 4, "Storm Court","Summon only storm knights.  Summon a storm champion as well.", "court")
		self.upgrades['chaos_court'] = (1, 4, "Chaos Court", "Summon only chaos knights.  Summon a chaos champion as well.", "court")

	def get_description(self):
		return ("Summon a void knight, a chaos knight, and a storm knight.\n"
				"Each knight has [{minion_health}_HP:minion_health], various resistances, and an arsenal of unique magical abilities.\n"
				"The caster takes [40_holy:holy] damage whenever a knight dies.").format(**self.fmt_dict())

	def cast(self, x, y):

		knights = [VoidKnight(), ChaosKnight(), StormKnight()]
		if self.get_stat('void_court'):
			knights = [VoidKnight(), VoidKnight(), VoidKnight(), champion(VoidKnight())]
		if self.get_stat('storm_court'):
			knights = [StormKnight(), StormKnight(), StormKnight(), champion(StormKnight())]
		if self.get_stat('chaos_court'):
			knights = [ChaosKnight(), ChaosKnight(), ChaosKnight(), champion(ChaosKnight())]

		for u in knights:
			apply_minion_bonuses(self, u)
			u.buffs.append(KnightBuff(self.caster))
			self.summon(u)
			yield

	def get_extra_examine_tooltips(self):
		return [VoidKnight(), StormKnight(), ChaosKnight(), self.spell_upgrades[0], champion(VoidKnight()), self.spell_upgrades[1], champion(StormKnight()), self.spell_upgrades[2], champion(ChaosKnight())]

from .KnightBuff import KnightBuff

