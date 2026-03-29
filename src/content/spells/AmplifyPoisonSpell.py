from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class AmplifyPoisonSpell(Spell):

	def on_init(self):
		self.name = "Amplify Venom"

		self.duration = 10
		self.tags = [Tags.Enchantment, Tags.Nature]
		self.level = 3

		self.range = 0

		self.max_charges = 8

		self.resistance_debuff = 100
		self.upgrades['resistance_debuff'] = (100, 3)
		self.upgrades['duration'] = (10, 1)
		self.upgrades['max_charges'] = (12, 2)
		self.upgrades['spread'] = (1, 2, "Spread Poison", "Amplify Poison spreads poison to nearby enemies (radius 2)")

	def get_description(self):
		return ("All [poisoned] enemies lose [100_poison:poison] resist for [{duration}_turns:duration].").format(**self.fmt_dict())

	def cast(self, x, y):

		units = [u for u in self.caster.level.units if are_hostile(u, self.caster) and u.has_buff(Poison)]
		random.shuffle(units)
		for u in units:
					
			# Unit died, or some crazy buff removed poison
			if not u.has_buff(Poison):
				continue

			if self.get_stat('spread'):
				for p in self.caster.level.get_points_in_ball(u.x, u.y, 2):
					unit = self.caster.level.get_unit_at(p.x, p.y)
					if unit and are_hostile(self.caster, unit):
						unit.apply_buff(Poison(), u.get_buff(Poison).turns_left)

			u.apply_buff(AmplifyPoisonBuff(self), self.get_stat('duration'))
			yield

from .AmplifyPoisonBuff import AmplifyPoisonBuff

