from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class MagnetizeSpell(Spell):

	def on_init(self):
		self.name = "Magnetize"
		self.tags = [Tags.Lightning, Tags.Metallic, Tags.Enchantment]

		self.level = 2
		self.max_charges = 10

		self.radius = 4
		self.pull_strength = 1
		self.stats.append('pull_strength')
		self.damage = 3

		self.range = 9
		self.requires_los = False

		self.duration = 5

		self.upgrades['radioactivity'] = (1, 4, "Radioactivity", "Lowers target's [lightning:lightning] and [arcane:arcane] resist by 75.")
		self.upgrades['electromagnetism'] = (1, 4, "Electromagnetism", "Deals [lightning:lightning] damage to all units in range rather than just adjacent units.")
		self.upgrades['cast_mercurize'] = (1, 7, "Liquid Magnetism", "Casts your Mercurize with 1 duration on adjacent enemy units.")


	def can_cast(self, x, y):
		unit = self.owner.level.get_unit_at(x, y)
		
		if not unit:
			return False

		if not ((Tags.Metallic in unit.tags) or (self.get_stat('universal'))):
			#keeping self.get_stat('universal') for now just in case we wanna keep that later
			return False

		return Spell.can_cast(self, x, y)

	def cast_instant(self, x, y):

		unit = self.owner.level.get_unit_at(x, y)
		if unit:
			if self.get_stat('radioactivity'):
				unit.resists[Tags.Lightning] -= 75
				unit.resists[Tags.Arcane] -= 75
			unit.apply_buff(MagnetizeBuff(self), self.get_stat('duration'))

	def get_description(self):
		return ("Magnetize target metallic unit.\n"
				"Enemy units within a [{radius}_tile:radius] radius of the magnetized unit are pulled [1_tiles:range] towards the unit each turn.\n" #appending 'pull_strength' doesn't seem to work for some reason?
				"Afterwards, adjacent enemy units are stunned for 1 turn. and take [{damage}_lightning:lightning] damage.\n"
				"Lasts [{duration}_turns:duration].").format(**self.fmt_dict())

from .MagnetizeBuff import MagnetizeBuff

