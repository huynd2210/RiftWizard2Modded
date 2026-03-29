from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class FireballSpell(Spell):

	def on_init(self):
		self.radius = 2
		self.damage = 9
		self.name = "Fireball"
		self.max_charges = 18
		self.range = 8
		self.element = Tags.Fire

		self.damage_type = Tags.Fire

		self.whiteflame_bonus = 0
		self.blueflame_bonus = 0

		self.tags = [Tags.Fire, Tags.Sorcery]
		self.level = 1

		self.upgrades['chaos'] = (1, 5, "Chaos Ball", "Fireball randomly deals [physical], [lightning], or [fire] damage.  If a unit is resistant to one or more of these damage types, fireball deals the damage type that unit is least resistant to.", "damage type")
		self.upgrades['ash'] = (1, 2, "Ash Ball", "Fireball blinds and poisons units for 4 turns.", "damage type")
		self.upgrades['meteor'] = (1, 3, "Meteor", "Units in the center tile take extra [physical] damage and are stunned for [3:duration] turns.")

	def get_description(self):
		return "Deals [{damage}:damage] [fire] damage to units in a [{radius}_tile:radius] burst.".format(**self.fmt_dict())

	def cast(self, x, y):
		dtypes = [Tags.Fire]
		if self.get_stat('chaos'):
			dtypes = [Tags.Fire, Tags.Lightning, Tags.Physical]

		damage = self.get_stat('damage')

		target = Point(x, y)

		if self.get_stat('meteor'):
			self.caster.level.deal_damage(target.x, target.y, damage, Tags.Physical, self)
			unit = self.caster.level.get_unit_at(target.x, target.y)
			if unit:
				unit.apply_buff(Stun(), self.get_stat('duration', base=2))

		for stage in Burst(self.caster.level, target, self.get_stat('radius')):
			for point in stage:

				random.shuffle(dtypes)
				unit = self.caster.level.get_unit_at(point.x, point.y)
				if unit:
					dtype = min(((unit.resists[t], t) for t in dtypes), key=lambda t : t[0])[1]
				else:
					dtype = random.choice(dtypes)

				self.caster.level.deal_damage(point.x, point.y, damage, dtype, self)

				if self.get_stat('ash') and unit:
					unit.apply_buff(BlindBuff(), self.get_stat('duration', base=5))
					unit.apply_buff(Poison(), self.get_stat('duration', base=5))

			yield

	def get_impacted_tiles(self, x, y):
		return [p for stage in Burst(self.caster.level, Point(x, y), self.get_stat('radius')) for p in stage]


