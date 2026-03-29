from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class BestowImmortality(Spell):

	def on_init(self):

		self.name = "Suspend Mortality"
		self.tags = [Tags.Dark, Tags.Holy, Tags.Enchantment]

		self.lives = 1
		self.level = 3

		self.max_charges = 8

		self.requires_los = False
		self.range = 8

		self.upgrades['lives'] = (2, 2, "Endlessness", "The target gains 3 reincarnations instead of just 1.")
		self.upgrades['mass'] = (1, 3, "Mass Immortality", "All allies with the same name as the target are also affected.")
		self.upgrades['essence'] = (1, 2, "Twilight Essence", "Targeted unit gains the [holy] and [undead] tags and 25 [holy] and [dark] resist.")

	def get_description(self):
		return "Target allied unit gains the ability to reincarnate on death."

	def can_cast(self, x, y):
		unit = self.caster.level.get_unit_at(x, y)
		return unit and unit != self.caster and not unit.is_player_controlled and Spell.can_cast(self, x, y)

	def get_impacted_tiles(self, x, y):
		unit = self.caster.level.get_unit_at(x, y)
		units = [unit]
		if self.get_stat('mass'):
			units = [u for u in self.owner.level.units if not are_hostile(self.caster, u) and u.name == unit.name]
		
		return [Point(u.x, u.y) for u in units]

	def cast(self, x, y):
		unit = self.caster.level.get_unit_at(x, y)
		units = [unit]
		if self.get_stat('mass'):
			units = [u for u in self.owner.level.units if not are_hostile(self.caster, u) and u.name == unit.name]

		for u in units:
			buff = u.get_buff(ReincarnationBuff)
			if not buff:
				u.apply_buff(ReincarnationBuff(self.get_stat('lives')))
			if buff:
				buff.lives += self.get_stat('lives')

			if self.get_stat('essence'):
				u.resists[Tags.Dark] += 25
				u.resists[Tags.Holy] += 25
				if Tags.Undead not in u.tags:
					u.tags.append(Tags.Undead)
				if Tags.Holy not in u.tags:
					u.tags.append(Tags.Holy)

			self.owner.level.show_path_effect(self.caster, u, [Tags.Holy, Tags.Dark], minor=True, inclusive=False)
			yield
			self.owner.level.show_effect(u.x, u.y, Tags.Buff_Apply, Tags.Holy.color)
			yield

	def get_ai_target(self):
		elligible_targets = [u for u in self.caster.level.get_units_in_ball(self.caster, self.range) if not are_hostile(u, self.caster) and self.can_cast(u.x, u.y)]
		if elligible_targets:
			random.shuffle(elligible_targets)
			
			def return_reincarnations(unit):
				buff = unit.get_buff(ReincarnationBuff)
				if buff:
					return buff.lives
				else:
					return -1
			
			return min(elligible_targets, key=lambda u: return_reincarnations(u))
		else:
			return None


