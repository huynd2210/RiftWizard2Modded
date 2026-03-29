from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class Darkness(Spell):

	def on_init(self):
		self.name = "Darkness"
		self.duration = 5
		self.max_charges = 3
		self.level = 3
		self.tags = [Tags.Dark, Tags.Enchantment]
		self.range = 0

		self.upgrades['darkvision'] = (1, 3, "Darkvision", "Doesn't blind you or your allies")
		self.upgrades['deal_clouds'] = (1, 5, "Dark Clouds", "Deal [5_dark:dark] damage to all enemies under clouds each turn.")
		self.add_upgrade(EternalDarknessUpgrade())

	def cast_instant(self, x, y):
		buff = DarknessBuff()
		if self.get_stat('darkvision'):
			buff.darkvision = True
		self.caster.apply_buff(buff, self.get_stat('duration'))

	def get_description(self):
		return ("Each turn, [blind] all units for [1_turn:duration].\n"
				+ text.blind_desc + '\n'
				#"[Demon] and [undead] units are unaffected.\n"
				"Lasts [{duration}_turns:duration]").format(**self.fmt_dict())

from .DarknessBuff import DarknessBuff
from .EternalDarknessUpgrade import EternalDarknessUpgrade

