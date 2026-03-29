from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class MagicMissile(Spell):

	def on_init(self):
		self.name = "Magic Missile"
		self.range = 12
		self.tags = [Tags.Arcane, Tags.Sorcery]
		self.level = 1

		self.damage = 11
		self.damage_type = Tags.Arcane

		self.max_charges = 25
		self.shield_burn = 0

		self.upgrades['shield_burn'] = (3, 2, "Shield Burn", "Magic Missile removes up to 3 SH from the target before dealing damage.")
		self.upgrades['disruption'] = (1, 3, "Disruption Bolt", "If Magic Missile targets an [arcane] unit, it deals [dark] and [holy] damage instead of [arcane].", 'bolt')
		self.upgrades['barrage'] = (1, 3, "Arcane Crossfire", "When you cast Magic Missile, up to [4:num_targets] additional missiles are fired from [arcane] allies in line of sight of the target.")
		self.upgrades['ricochet'] = (1, 5, "Ricochet", "Magic Missile bounces up to [2:num_targets] times to targets in range and line of sight of the target.")

	def cast(self, x, y):
		dtypes = [Tags.Arcane]

		bolts = [(self.caster, Point(x, y))]

		if self.get_stat('barrage'):
			candidates = [u for u in self.owner.level.get_units_in_los(Point(x, y))]
			candidates = [c for c in candidates if Tags.Arcane in c.tags and not are_hostile(self.caster, c)]
			random.shuffle(candidates)

			for c in candidates[:self.get_stat('num_targets', base=4)]:
				bolts.append((c, Point(x, y)))

		if self.get_stat('ricochet'):
			prev_target = Point(x, y)
			for _ in range(self.get_stat('num_targets', base=2)):
				candidates = [u for u in self.owner.level.get_units_in_los(Point(x, y))]
				candidates = [u for u in candidates if Point(u.x, u.y) != prev_target]
				candidates = [c for c in candidates if are_hostile(self.caster, c) and distance(c, prev_target) < self.get_stat('range')]
				if not candidates:
					break

				next_target = random.choice(candidates)
				bolts.append((prev_target, next_target))
				prev_target = next_target

		for origin, target in bolts:
			self.caster.level.show_beam(origin, target, Tags.Arcane)

			unit = self.caster.level.get_unit_at(target.x, target.y)
		
			if unit:
				if self.get_stat('shield_burn'):
					unit.shields -= self.get_stat('shield_burn')
					unit.shields = max(unit.shields, 0)
				if self.get_stat('disruption') and Tags.Arcane in unit.tags:
					dtypes = [Tags.Holy, Tags.Dark]

			for dtype in dtypes:
				self.caster.level.deal_damage(target.x, target.y, self.get_stat('damage'), dtype, self)
				if len(dtypes)> 1:
					for i in range(4):
						yield

			yield

	def get_description(self):
		return "Deal [{damage}_arcane:arcane] damage to the target.".format(**self.fmt_dict())


