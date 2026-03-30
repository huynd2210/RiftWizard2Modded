from Level import *

from CommonContent import *

import random


class CyclopsAllyBat(Spell):

	def on_init(self):
		self.name = "Swat Ally"
		self.description = "Bats an adjacent unit towards an enemy"
		self.damage = 13
		self.range = 15
		self.damage_type = Tags.Physical

	def get_chump(self, x, y):
		target = Point(x, y)
		adj_points = self.caster.level.get_adjacent_points(self.caster, filter_walkable=False)
		possible_chumps = []
		for p in adj_points:
			unit = self.caster.level.get_unit_at(p.x, p.y)
			if unit == self.caster:
				continue
			if not unit:
				continue
			if not self.caster.level.can_see(target.x, target.y, p.x, p.y):
				continue
			if not unit.can_teleport():
				continue
			possible_chumps.append(unit)
		if possible_chumps:
			return random.choice(possible_chumps)
		else:
			return None

	def can_cast(self, x, y):
		if self.get_chump(x, y) is None:
			return False
		if not self.caster.level.get_summon_point(x, y, radius_limit=1, diag=True):
			return False
		return self.get_chump(x, y) is not None and Spell.can_cast(self, x, y)

	def cast(self, x, y):
		
		target = self.caster.level.get_unit_at(x, y)
		if not target:
			return

		chump = self.get_chump(target.x, target.y)
		if not chump:
			return

		dest = self.caster.level.get_summon_point(x, y, radius_limit=1, diag=True)
		if not dest:
			return

		for p in self.caster.level.get_points_in_line(chump, dest, find_clear=True):
			self.caster.level.leap_effect(p.x, p.y, Tags.Physical.color, chump)
			yield

		self.caster.level.act_move(chump, dest.x, dest.y, teleport=True)
		
		target.deal_damage(self.get_stat('damage'), Tags.Physical, self)
		chump.deal_damage(self.get_stat('damage'), Tags.Physical, self)
