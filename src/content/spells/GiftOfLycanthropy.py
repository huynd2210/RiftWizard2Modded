from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class GiftOfLycanthropy(Spell):

	def on_init(self):
		self.name = "Gift of Lycanthropy"
		self.tags = [Tags.Enchantment, Tags.Blood, Tags.Nature]

		self.can_target_empty = False

		self.hp_cost = 6
		self.max_charges = 7
		self.level = 3

		self.upgrades['hp_bonus'] = (1, 3, "Greater Werewolf", "The targeted unit gains 80 max HP")
		self.upgrades['shaman'] = (1, 5, "Werewolf Shaman", "The targeted unit gains your lifetap spell on a 7 turn cooldown")
		self.upgrades['howler'] = (1, 8, "Werewolf Howler", "The targeted unit gains your summon wolf spell on a 7 turn cooldown")

	def get_description(self):
		return ("Target unit becomes a Lycanthrope, regenerating 5 hp per turn and turning into a wolf on death.  If the wolf survives, it returns to its original form.\n"
			   "Cannot target units that already respawn or split.\n")

	def can_cast(self, x, y):
		unit = self.owner.level.get_unit_at(x, y)
		
		if not unit:
			return False

		if not BossSpawns.check_death_buffs(unit):
			return False

		if are_hostile(self.caster, unit):
			return False

		return Spell.can_cast(self, x, y)


	def cast_instant(self, x, y):
		unit = self.owner.level.get_unit_at(x, y)
		if not unit:
			return

		unit.Anim = None

		BossSpawns.apply_modifier(BossSpawns.Lycanthrope, unit)

		if self.get_stat('hp_bonus'):
			unit.max_hp += 80
			unit.cur_hp += 80

		if self.get_stat('shaman'):
			grant_minion_spell(BloodTapSpell, unit, self.caster, cool_down=7)

		if self.get_stat('howler'):
			grant_minion_spell(SummonWolfSpell, unit, self.caster, cool_down=7)

from .BloodTapSpell import BloodTapSpell
from .SummonWolfSpell import SummonWolfSpell

