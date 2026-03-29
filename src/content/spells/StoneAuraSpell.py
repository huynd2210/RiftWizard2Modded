from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class StoneAuraSpell(Spell):

	def on_init(self):
		self.range = 0
		self.name = "Petrification Aura"
		self.tags = [Tags.Arcane, Tags.Enchantment]
		self.level = 4

		self.max_charges = 3
		self.num_targets = 3

		self.duration = 7

		self.petrify_duration = 2
		self.radius = 7

		self.upgrades['crumbling_aura'] = (1, 3, "Crumbling Aura", "Each turn, all petrified enemies within the aura with [16:damage] or less hp are instantly killed.")
		self.upgrades['wormification'] = (1, 4, "Wormification Aura", "Enemies slain while petrified within the range of the aura, the enemy is raised as a rock worm.")
		self.upgrades['glassify'] = (1, 5, "Glassify", "Turn enemies to glass instead of stone, making them take double physical damage instead of one quarter.")

	def get_description(self):
		return ("Each turn, inflict [petrify] on up to [{num_targets}:num_targets] unpetrified enemy units in a [{radius}_tile:radius] radius each turn.\n" +
				text.petrify_desc + '\n'
				"Lasts [{duration}_turns:duration].").format(**self.fmt_dict())

	def cast_instant(self, x, y):
		self.caster.apply_buff(StoneAuraBuff(self), self.get_stat('duration'))

	def get_extra_examine_tooltips(self):
		return [self.spell_upgrades[0], self.spell_upgrades[1], RockWurm(), self.spell_upgrades[2]]

from .StoneAuraBuff import StoneAuraBuff

