from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class RegenAuraSpell(Spell):

	def on_init(self):
		self.name = "Regeneration Aura"
		self.heal = 4
		self.duration = 8
		self.range = 0
		self.radius = 10

		self.max_charges = 4
		self.level = 2

		self.tags = [Tags.Enchantment, Tags.Nature]

		self.whole_map = 0
		self.upgrades['heal'] = (4, 2)
		self.upgrades['duration'] = (8, 1)
		self.upgrades['whole_map'] = (1, 4, "Global", "The aura heals all allies on the level")

	def get_description(self):
		return ("Each turn for [{duration}_turns:duration], all allied units in a [{radius}_tile:radius] radius are healed for [{heal}_HP:heal].").format(**self.fmt_dict())

	def cast_instant(self, x, y):
		self.caster.apply_buff(HealAuraBuff(self.get_stat('heal'), self.get_stat('radius'), whole_map=self.get_stat('whole_map')), self.get_stat('duration'))


