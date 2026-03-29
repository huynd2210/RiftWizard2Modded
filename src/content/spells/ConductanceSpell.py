from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class ConductanceSpell(Spell):

	def on_init(self):
		self.name = "Conductance"
		self.tags = [Tags.Lightning, Tags.Enchantment]
		self.level = 4
		self.max_charges = 12

		self.resistance_debuff = 50

		self.duration = 10
		self.copies = 1
		self.upgrades['copies'] = (1, 2, "Multicopy", "Make 1 extra copy of lightning spells cast on the target")
		self.upgrades['resistance_debuff'] = (50, 2)
		self.upgrades['max_charges'] = (6, 2)

	def can_cast(self, x, y):
		return self.caster.level.get_unit_at(x, y) and Spell.can_cast(self, x, y)

	def cast_instant(self, x, y):
		unit = self.caster.level.get_unit_at(x, y)
		if unit:
			buff = ConductanceBuff()
			buff.copies = self.get_stat('copies')
			buff.resists[Tags.Lightning] = -self.get_stat('resistance_debuff')
			unit.apply_buff(buff, self.get_stat('duration'))

	def get_description(self):
		return ("Curse an enemy with the essence of conductivity.\n"
				"That enemy loses [50_lightning:lightning] resist.\n"
				"Whenever you cast a [lightning] spell targeting that enemy, copy that spell.\n"
				"Lasts [{duration}_turns:duration].").format(**self.fmt_dict())

from .ConductanceBuff import ConductanceBuff

