from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class RestlessDead(Spell):

	def on_init(self):
		self.name = "The Restless Dead"
		self.level = 4
		self.tags = [Tags.Dark, Tags.Enchantment, Tags.Conjuration]
		self.duration = 20
		self.range = 0
		self.max_charges = 3
		self.minion_damage = 5

		self.upgrades['salvage'] = (1, 2, "Junk Golems", "Whenever an enemy constructs dies, raise it as a junk golem.")
		self.upgrades['spirit_catcher'] = (1, 3, "Elemental Spirits", "Whenever an enemy fire, ice or lightning unit dies, a random summoned ally gains 100 resistance to that element and a ranged attack of that type.  Each ally can gain only 1 such buff.")
		self.upgrades['friendly'] = (1, 2, "Restless Minions", "Allies can also be raised by Restless Dead")

	def get_description(self):
		return ("Whenever a living enemy dies, raise it as a skeleton.\n"
				"Raised skeletons have max HP equal to that of the slain unit, and deal [{minion_damage}_physical:physical] damage in melee.\n"
				"Skeletons of flying units can fly.\n"
				"This effect lasts [{duration}_turns:duration].").format(**self.fmt_dict())

	def cast_instant(self, x, y):
		self.caster.apply_buff(RestlessDeadBuff(self), self.get_stat('duration'))

	def example_skeleton(self):
		skeleton = Unit()
		skeleton.name = "Skeletal"
		skeleton.max_hp = 0
		skeleton.spells.append(SimpleMeleeAttack(5))
		skeleton.tags.append(Tags.Undead)
		return skeleton

	def example_junk_golem(self):
		g = Golem()
		g.asset_name = 'golem_junk'
		g.name = "Junk Golem"
		g.spells = [SimpleMeleeAttack(5)]
		g.tags.append(Tags.Undead)
		g.max_hp = 0
		return g

	def get_extra_examine_tooltips(self):
		return [self.example_skeleton(), self.spell_upgrades[0], self.example_junk_golem(), self.spell_upgrades[1], self.spell_upgrades[2]]

from .RestlessDeadBuff import RestlessDeadBuff

