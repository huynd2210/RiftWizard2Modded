from Level import *

from CommonContent import *

import random


class MonsterChainLightning(Spell):

	def on_init(self):
		self.name = "Chain Lightning"
		self.range = 9

		self.damage = 7
		self.element = Tags.Lightning
		self.arc_range = 4

		self.damage_type = Tags.Lightning

	def cast(self, x, y):

		prev = self.caster
		target = self.caster.level.get_unit_at(x, y) or Point(x, y)
		already_hit = set()

		while target or prev == self.caster:

			for p in self.caster.level.get_points_in_line(prev, target, find_clear=True)[1:]:
				self.caster.level.deal_damage(p.x, p.y, 0, Tags.Lightning, self)
				yield

			self.caster.level.deal_damage(target.x, target.y, self.get_stat('damage'), self.element, self)
			yield

			already_hit.add(target)

			units = [u for u in self.caster.level.get_units_in_ball(target, self.arc_range) if self._can_arc(u, target, already_hit)]
			
			prev = target
			if units:
				target = random.choice(units)
			else:
				target = None

	def _can_arc(self, u, prev, already_hit):
		if not self.caster.level.are_hostile(self.caster, u):
			return False
		if u in already_hit:
			return False
		if not self.caster.level.can_see(prev.x, prev.y, u.x, u.y):
			return False
		return True

	def get_description(self):
		return "Chains to targets up to %d tiles away." % self.arc_range

	def can_threaten(self, x, y):
		return self.can_threaten_corner(x, y, self.arc_range)

	def get_ai_target(self):
		# Target as if it were a fireball of radius arc_range
		return self.get_corner_target(self.arc_range)
