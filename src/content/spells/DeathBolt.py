from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class DeathBolt(Spell):

	def on_init(self):
		self.name = "Death Bolt"
		self.tags = [Tags.Dark, Tags.Sorcery, Tags.Conjuration]
		self.level = 1
		self.damage = 9
		self.element = Tags.Dark
		self.range = 8
		self.max_charges = 15

		self.upgrades['soulbattery'] = (1, 2, "Soul Battery", "Deathbolt gains 3 damage whenever it slays a target, lasts until next realm.")
		self.upgrades['winter'] = (1, 3, "Winter Bolt", "Deathbolt also deals ice damage")
		self.upgrades['chaos'] = (1, 5, "Chaos Skeletons", "Raised skeletons are Chaos skeletons, gaining resistances, a chaos ball attack, and spawning a number of imps on death proportional to their max hp.")

		self.can_target_empty = False
		self.minion_damage = 5

	def cast_instant(self, x, y):		
		unit = self.caster.level.get_unit_at(x, y)
		if unit and Tags.Living in unit.tags:
			# Queue the skeleton raise as the first spell to happen after the damage so that it will pre-empt stuff like ghostfire
			self.caster.level.queue_spell(self.try_raise(self.caster, unit))

		self.caster.level.show_beam(self.caster, Point(x, y), Tags.Dark)

		damage = self.caster.level.deal_damage(x, y, self.get_stat('damage'), Tags.Dark, self)
		if self.get_stat('winter'):
			self.caster.level.deal_damage(x, y, self.get_stat('damage'), Tags.Ice, self)

		if unit and not unit.is_alive() and self.get_stat('soulbattery'):
			self.caster.apply_buff(SoulCharge())

	# Just for tooltips
	def skeleton(self):
		skeleton = Unit()
		skeleton.name = "Skeletal"
		skeleton.max_hp = 0
		skeleton.spells.append(SimpleMeleeAttack(5))
		skeleton.tags.append(Tags.Undead)
		return skeleton
	
	def try_raise(self, caster, unit):
		if unit and unit.cur_hp <= 0 and not self.caster.level.get_unit_at(unit.x, unit.y):
			skeleton = raise_skeleton(caster, unit, source=self)
			if skeleton:
				if self.get_stat('chaos'):
					BossSpawns.apply_modifier(BossSpawns.Chaostouched, skeleton)

				apply_minion_bonuses(self, skeleton)
				skeleton.cur_hp = skeleton.max_hp # Since weve already added unit to level in this case
			yield

	def get_description(self):
		return ("Deals [{damage}_dark:dark] damage to one target.\n"
				"Slain living units are raised as skeletons.\n"
				"Raised skeletons have max HP equal to that of the slain unit, and deal [{minion_damage}_physical:physical] damage in melee.\n"
				"Skeletons of flying units can fly.").format(**self.fmt_dict())

	def get_extra_examine_tooltips(self):
		return [self.skeleton()] + self.spell_upgrades

from .SoulCharge import SoulCharge

