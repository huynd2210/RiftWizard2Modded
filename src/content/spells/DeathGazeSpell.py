from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class DeathGazeSpell(Spell):

	def on_init(self):
		self.name = "Vampiric Gaze"
		self.range = 0
		self.tags = [Tags.Dark, Tags.Blood, Tags.Sorcery]
		self.level = 4
		self.max_charges = 10
		self.damage = 6
		self.hp_cost = 5

		self.upgrades['toxic_gaze'] = (1, 3, "Toxic Gaze", "Vampiric Gaze also deals poison damage")
		self.upgrades['vampire_tax'] = (1, 4, "Vampiric Tax", "You heal for 100% of the damage dealt")
		self.upgrades['refract'] = (1, 6, "Refracting Gaze", "Each bolt bounces once to a random enemy in line of sight of the original target")
		
	def get_description(self):
		return ("Fire a bolt from each ally dealing [{damage}_dark:dark] damage to a random enemy in line of sight."
				"Heal each ally for the damage dealt by the corresponding bolt.").format(**self.fmt_dict())

	def cast(self, x, y):
		bolts = []
		for unit in self.caster.level.units:
			if unit == self.caster or self.caster.level.are_hostile(self.caster, unit):
				continue

			possible_targets = [u for u in self.caster.level.units if self.caster.level.are_hostile(unit, u) and self.caster.level.can_see(unit.x, unit.y, u.x, u.y)]
			if possible_targets:
				target = random.choice(possible_targets)
				bolts.append(self.bolt(unit, target))

		while bolts:
			bolts = [b for b in bolts if next(b)]
			yield
			
	def bolt(self, source, target, bounce_origin=None):

		disp_tag = Tags.Dark
		bolt_start = bounce_origin if bounce_origin else source
		for point in Bolt(self.caster.level, bolt_start, target):
			# TODO- make a flash using something other than deal_damage
			self.caster.level.deal_damage(point.x, point.y, 0, disp_tag, self)
			if self.get_stat('toxic_gaze'):
				if disp_tag == Tags.Dark:
					disp_tag = Tags.Poison
				else:
					disp_tag = Tags.Dark
			yield True

		damage = self.get_stat('damage')
		dealt = target.deal_damage(damage, Tags.Dark, self)

		if self.get_stat('toxic_gaze'):
			dealt += target.deal_damage(damage, Tags.Poison, self)

		if dealt:
			# Heal the unit
			source.heal(dealt, self)
			# Heal the caster if upgraded
			if self.get_stat('vampire_tax'):
				self.caster.heal(dealt, self)

		if (bounce_origin is None) and self.get_stat('refract'):
			possible_targets = [u for u in self.caster.level.units if self.caster.level.are_hostile(self.owner, u) and self.caster.level.can_see(target.x, target.y, u.x, u.y)]
			if possible_targets:
				new_target = random.choice(possible_targets)
				bolt = self.bolt(source, new_target, bounce_origin=target)
				while next(bolt):
					yield True

		yield False


