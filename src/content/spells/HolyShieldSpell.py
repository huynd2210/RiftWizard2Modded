from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class HolyShieldSpell(Spell):

	def on_init(self):
		self.name = "Holy Armor"

		self.tags = [Tags.Holy, Tags.Enchantment]
		self.level = 3
		self.duration = 9
		self.resist = 50
		self.max_charges = 6

		self.upgrades['resist'] = (25, 1, "Greater Armor")
		self.upgrades['crystal_armor'] = (1, 2, "Crystal Armor", "Also provides resistance to [arcane:arcane], [holy:holy], and [ice:ice].")
		self.upgrades['smiting_thorns'] = (1, 3, "Smiting Thorns", "Whenever you take damage from an enemy, deal [7_lightning:lightning] damage to the source.")

		self.range = 0

	def cast_instant(self, x, y):
		tags = [Tags.Fire, Tags.Lightning, Tags.Dark, Tags.Physical]
		if self.get_stat('crystal_armor'):
			tags.append(Tags.Arcane)
			tags.append(Tags.Holy)
			tags.append(Tags.Ice)
		buff = HolyShieldBuff(self.get_stat('resist'), tags, thorns=self.get_stat('smiting_thorns'))
		self.caster.apply_buff(buff, self.get_stat('duration'))

	def get_description(self):
		return ("Gain [{resist}_physical:physical] resist.\n"
				"Gain [{resist}_fire:fire] resist.\n"
				"Gain [{resist}_lightning:lightning] resist.\n"
				"Gain [{resist}_dark:dark] resist.\n"
				"Lasts [{duration}_turns:duration].").format(**self.fmt_dict())

from .HolyShieldBuff import HolyShieldBuff

