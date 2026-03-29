from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class BloodTapSpell(Spell):

	def on_init(self):
		self.name = "Lifedrain"
		self.tags = [Tags.Blood, Tags.Dark, Tags.Enchantment]
		self.level = 1
		self.hp_cost = 1

		self.max_charges = 20

		self.duration = 15
		self.damage = 3

		self.range = 6

		self.upgrades['bond'] = (1, 4, "Blood Bond", "Lifedrain also heals [2:num_targets] random [living] allies.", "ultimate")
		self.upgrades['chain'] = (1, 4, "Life Funnel", "Lifedrain also drains life from [2:num_targets] random enemy units up to [3_tiles:radius] away from the target.", "ultimate")
		self.upgrades['requires_los'] = (-1, 2, "Blindcasting", "Lifedrain can be cast without line of sight")
		
		self.stacking = 0

		# Mass Lifedrain: Apply in a 3x3 area
		# Soul Drain: If a unit dies under the effect of lifedrain, regain a charge of life drain
		self.can_target_empty = False

	def get_impacted_tiles(self, x, y):
		if not self.get_stat('chain'):
			return [Point(x, y)]
		else:
			return Spell.get_impacted_tiles(self, x, y)

	def get_description(self):
		return ("Deals [{damage}_dark:dark] damage to target unit each turn for [{duration}_turns:duration], healing the caster for the same amount.").format(**self.fmt_dict())

	def cast_instant(self, x, y):
		for p in self.owner.level.get_points_in_line(self.caster, Point(x, y)):
			self.owner.level.show_effect(p.x, p.y, Tags.Blood, minor=True)
		u = self.owner.level.get_unit_at(x, y)
		if u:
			debuff = BloodTapDebuff(self)
			if self.stacking:
				debuff.stack_type = STACK_INTENSITY
			u.apply_buff(debuff, self.get_stat('duration'))  

	def get_ai_target(self):
		potentials = [u for u in self.owner.level.units if self.can_cast(u.x, u.y) and are_hostile(u, self.caster)]
		if potentials:
			return random.choice(potentials)

	def can_threaten(self, x, y):
		return distance(self.caster, Point(x, y)) < self.get_stat('range') and self.caster.level.can_see(self.caster.x, self.caster.y, x, y)

from .BloodTapDebuff import BloodTapDebuff

