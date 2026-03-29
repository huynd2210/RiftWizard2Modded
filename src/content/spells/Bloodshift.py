from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class Bloodshift(Spell):

	def on_init(self):
		self.name = "Bloodshift"
		
		self.tags = [Tags.Blood, Tags.Dark, Tags.Sorcery]
		
		self.range = 6
		self.radius = 4
		
		self.max_charges = 9
		self.hp_cost = 8

		self.level = 3

		self.damage = 18

		self.upgrades['radius'] = (2, 4)
		self.upgrades['damage'] = (13, 3)
		self.upgrades['max_charges'] = (5, 2)
		self.upgrades['range'] = (3, 2)
		self.upgrades['toxicity'] = (1, 4, "Toxic Shift", "Bloodshift also deals [poison] damage, though this damage does not cause healing.")

	def get_description(self):
		return ("Enemies in a [{radius}_tile:radius] burst take [{damage}_dark:dark] damage.\n"
				"Whenever an enemy is dealt damage this way, you or a random wounded ally in the targeted area is healed for half that amount.\n").format(**self.fmt_dict())

	def cast(self, x, y):
		target = Point(x, y)

		ally_candidates = []
		# First gather heal candidaes
		for stage in Burst(self.caster.level, target, self.get_stat('radius')):
			for point in stage:

				unit = self.owner.level.get_unit_at(point.x, point.y)
				if not unit:
					continue

				if not are_hostile(unit, self.caster) and unit.cur_hp <= unit.max_hp:
					ally_candidates.append(unit)

		for stage in Burst(self.caster.level, target, self.get_stat('radius')):
			for point in stage:

				unit = self.caster.level.get_unit_at(point.x, point.y)
				
				if not unit:
					self.caster.level.show_effect(point.x, point.y, Tags.Blood, minor=True)
					if self.get_stat('toxicity'):
						self.caster.level.show_effect(point.x, point.y, Tags.Poison, minor=True)
					continue

				if not are_hostile(self.caster, unit):
					continue

				dmg = unit.deal_damage(self.get_stat('damage'),  Tags.Dark, self)
				if self.get_stat('toxicity'):
					self.caster.level.deal_damage(point.x, point.y, self.get_stat('damage'), Tags.Poison, self)

				heal = dmg // 2
				if heal:
					if ally_candidates:
						candidate = random.choice(ally_candidates)
						candidate.deal_damage(-heal, Tags.Heal, self)
						if candidate.cur_hp >= candidate.max_hp:
							ally_candidates.remove(candidate)

			yield

	def get_impacted_tiles(self, x, y):
		return [p for stage in Burst(self.caster.level, Point(x, y), self.get_stat('radius')) for p in stage]


