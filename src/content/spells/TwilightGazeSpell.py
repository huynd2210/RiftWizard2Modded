from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class TwilightGazeSpell(Spell):

	def on_init(self):
		self.name = "Twilight Gaze"

		self.level = 6
		self.max_charges = 4
		
		self.resistance_debuff = 50
		self.duration = 10

		self.upgrades['resistance_debuff'] = (50, 3)
		self.upgrades['duration'] = (10, 2)
		self.upgrades['arcane'] = (1, 3, "Arcane Gaze", "Twilight Gaze also reduces [arcane] resist.")

		self.tags = [Tags.Holy, Tags.Dark, Tags.Enchantment]
		self.range = 0

	def get_description(self):
		return ("All enemies in line of sight lose [{resistance_debuff}_dark:dark] resist and [{resistance_debuff}_holy:holy] resist.\n"
				"Lasts [{duration}_turns:duration].").format(**self.fmt_dict())

	def cast(self, x, y):
		units = [u for u in self.caster.level.get_units_in_los(self.caster) if are_hostile(u, self.caster)]
		units.sort(key=lambda u: distance(self.caster, u)) 
		for u in units:
			u.apply_buff(TwilightGazeBuff(self), self.get_stat('duration'))
			yield

from .TwilightGazeBuff import TwilightGazeBuff

