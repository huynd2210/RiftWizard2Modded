from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class SlimeformSpell(Spell):

	def on_init(self):
		self.name = "Slime Form"
		self.tags = [Tags.Arcane, Tags.Enchantment, Tags.Conjuration]
		self.level = 5
		self.max_charges = 2
		self.range = 0
		self.duration = 8

		self.upgrades['fire_slimes'] = (1, 1, "Fire Slime", "Gain a chance to summon fire slime.")
		self.upgrades['ice_slimes'] = (1, 2, "Ice Slime", "Gain a chance to summon ice slime.")
		self.upgrades['void_slimes'] = (1, 3, "Void Slime", "Gain a chance to summon void slime.")

		ex = GreenSlime()

		self.minion_health = ex.max_hp
		self.minion_damage = ex.spells[0].damage
		self.minion_range = 3

	def get_description(self):
		return ("Assume slime form for [{duration}_turns:duration].\n"
				"Gain [50_physical:physical] resist while in slime form.\n"
				"Gain [100_poison:poison] resist while in slime form.\n"
				"Summon a friendly slime each turn while in slime form.\n"
				"Slimes have [{minion_health}_HP:minion_health], have a 50% chance each turn to gain 1 max HP, and split into two slimes upon reaching twice their starting HP.\n"
				"Slimes have a melee attack which deals [{minion_damage}_poison:poison] damage.").format(**self.fmt_dict())

	def cast_instant(self, x, y):
		self.caster.apply_buff(SlimeformBuff(self), self.get_stat('duration'))

	def get_extra_examine_tooltips(self):
		return [GreenSlime(), self.spell_upgrades[0], RedSlime(), self.spell_upgrades[1], IceSlime(), self.spell_upgrades[2], VoidSlime()]

from .SlimeformBuff import SlimeformBuff

