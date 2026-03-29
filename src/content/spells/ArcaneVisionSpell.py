from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class ArcaneVisionSpell(Spell):

	def on_init(self):
		self.name = "Mystic Vision"
		self.range = 0
		self.max_charges = 4
		self.duration = 8
		self.bonus = 5
		self.tags = [Tags.Enchantment, Tags.Arcane]
		self.level = 3

		self.upgrades['duration'] = (8, 2)
		self.upgrades['bonus'] = (5, 4)
		self.upgrades['aura'] = (1, 5, "Vision Aura", "Mystic vision affects all allied units")

	def cast_instant(self, x, y):
		buff = GlobalAttrBonus('range', self.get_stat('bonus'))
		buff.name = "Mystic Vision"
		self.caster.apply_buff(buff, self.get_stat('duration'))

		if self.get_stat('aura'):
			for u in self.owner.level.units:
				if are_hostile(self.owner, u):
					continue
				buff = GlobalAttrBonus('range', self.get_stat('bonus'))
				buff.name = "Mystic Vision"
				u.apply_buff(buff, self.get_stat('duration'))

	def get_description(self):
		return ("All other spells gain [{bonus}_range:range].\n"
				"Lasts [{duration}_turns:duration].").format(**self.fmt_dict())


