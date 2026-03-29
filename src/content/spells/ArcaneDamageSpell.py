from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class ArcaneDamageSpell(Spell):

	def on_init(self):
		self.name = "Mystic Power"
		self.range = 0
		self.max_charges = 7
		self.duration = 8
		self.bonus = 7
		self.tags = [Tags.Enchantment, Tags.Arcane]
		self.level = 3

		self.upgrades['duration'] = (8, 2)
		self.upgrades['bonus'] = (4, 4, "Damage Bonus")
		self.upgrades['stackable'] = (1, 4, "Intensity", "Mystic Power stacks in intensity instead of duration")

	def cast_instant(self, x, y):
		buff = GlobalAttrBonus('damage', self.get_stat('bonus'))
		buff.name = "Mystic Power"
		buff.stack_type = STACK_DURATION if not self.get_stat('stackable') else STACK_INTENSITY
		self.caster.apply_buff(buff, self.get_stat('duration'))

	def get_description(self):
		return ("All spells and skills gain [{bonus}_damage:damage].\n"
				"Lasts [{duration}_turns:duration].").format(**self.fmt_dict())


