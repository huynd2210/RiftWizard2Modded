from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class EyeOfLightningSpell(Spell):

	def on_init(self):
		self.range = 0
		self.max_charges = 4
		self.name = "Eye of Lightning"
		self.damage = 15
		self.element = Tags.Lightning
		self.duration = 30
		self.shot_cooldown = 3

		self.stats.append('shot_cooldown')

		self.replacement_spell = ThunderStrike

		self.upgrades['healing'] = (1, 3, "Archon Eye", "Allies along the beam are healed for [15:damage] and gain [1_SH:shields]")
		self.upgrades['replace_cast'] = (1, 4, "Eye of Thunderstrike", "Eye of Lightning casts your Thunderstrike spell.")
		self.upgrades['applies_buff'] = (1, 4, "Penetrating Gaze", "Eye of Lightning applies a non-stacking -50 Lightning resist to target.")

		self.tags = [Tags.Lightning, Tags.Enchantment, Tags.Eye]
		self.level = 2

	def cast_instant(self, x, y):
		buff = LightningEyeBuff(self.get_stat('damage'), self.get_stat('shot_cooldown'), self)
		buff.element = self.element
		self.caster.apply_buff(buff, self.get_stat('duration'))

	def get_description(self):
		return ("Every [{shot_cooldown}_turns:shot_cooldown], deals [{damage}_lightning:lightning] damage to a random enemy unit in line of sight.\n"
				"Lasts [{duration}_turns:duration].").format(**self.fmt_dict())

from .LightningEyeBuff import LightningEyeBuff
from .ThunderStrike import ThunderStrike

