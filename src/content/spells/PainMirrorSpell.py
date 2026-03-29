from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class PainMirrorSpell(Spell):

	def on_init(self):
		self.name = "Pain Mirror"
		self.range = 0
		self.duration = 14
		self.hp_cost = 11

		self.level = 4

		self.max_charges = 1

		self.upgrades['flesh_harvest'] = (1, 3, "Flesh Harvest", "For every 100 damage taken during Pain Mirror, gain a charge of Summon Flesh Fiend.")
		self.upgrades['gain_resists'] = (1, 5, "Dulled Pain", "Gain 25% resist to [dark:dark], [arcane:arcane], [fire:fire], [lightning:lightning], and [physical:physical] damage during pain mirror.")
		self.upgrades['deal_fire'] = (1, 6, "Burning Pain", "Additionally deal [fire:fire] damage.")

		self.tags = [Tags.Blood, Tags.Enchantment]

	def cast_instant(self, x, y):
		buff = PainMirror(self)
		buff.asset = ["status", "pain_mirror"]
		if self.get_stat('deal_fire'):
			buff.dmg_tags.append(Tags.Fire)
		if self.get_stat('gain_resists'):
			tags = [Tags.Dark, Tags.Arcane, Tags.Fire, Tags.Lightning, Tags.Physical]
			for tag in tags:
				buff.resists[tag] = 25
		self.caster.apply_buff(buff, self.get_stat('duration'))

	def get_description(self):
		return ("Whenever you take damage, deal that much [dark] damage to all enemies in line of sight.\n"
				"Lasts [{duration}_turns:duration].").format(**self.fmt_dict())

from .PainMirror import PainMirror

