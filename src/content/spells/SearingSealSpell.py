from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class SearingSealSpell(Spell):

	def on_init(self):
		self.name = "Searing Seal"
		
		self.tags = [Tags.Fire, Tags.Enchantment]
		self.level = 4
		self.max_charges = 6
		self.range = 0
		self.duration = 6

		self.upgrades['slow_burn'] = (1, 4, "Slow Burn", "On expiring and dealing damage, gain a buff that redeals half the damage, then, finally, one that deals a third of it.")
		self.upgrades['chaos_seal'] = (1, 4, "Chaos Seal", "Gains charges separately from [fire:fire], [lightning:lightning], and [physical:physical] damage, and redeals each on expiration.")
		self.upgrades['fire_harvest'] = (1, 5, "Fire Harvest", "For every 100 damage dealt, summon a flame spirit.")

	def get_description(self):
		return ("Gain Seal of Searing.\n"
				"Whenever a unit takes [fire] damage, the seal gains that many charges.\n"
				"When the seal expires, it deals [1_fire:fire] damage to all enemies in line of sight for every 5 charges it has.\n"
				"The seal lasts [{duration}_turns:duration].\n"
				"Recasting the spell will expire the current seal and create a new one.").format(**self.fmt_dict())

	def cast_instant(self, x, y):
		self.caster.apply_buff(SearingSealBuff(self), self.get_stat('duration'))

from .SearingSealBuff import SearingSealBuff

