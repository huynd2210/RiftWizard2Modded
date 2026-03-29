from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class Teleport(Spell):

	def on_init(self):
		self.range = 16
		self.requires_los = False
		self.name = "Teleport"
		self.max_charges = 1

		self.tags = [Tags.Sorcery, Tags.Arcane, Tags.Translocation]
		self.level = 5

		self.upgrades['quick_cast'] = (1, 4, "Quickcast", "Casting Teleport only takes half a turn.")
		self.upgrades['group_teleport'] = (1, 4, "Group Teleport", "Teleport also teleports up to [10:num_targets] ally units with you.")
		self.upgrades['void_teleport'] = (1, 5, "Void Teleport", "Teleport deals arcane damage to all enemy units in line of sight of the targeted tile equal to its maximum number of charges.")

	def get_description(self):
		return "Teleport to target tile"

	def can_cast(self, x, y):
		return Spell.can_cast(self, x, y) and self.caster.level.can_move(self.caster, x, y, teleport=True)

	def _do_group_teleport(self, x, y):
		eligible_targets = [u for u in self.caster.level.units if not are_hostile(u, self.caster) and u != self.caster]
		if eligible_targets:
			random.shuffle(eligible_targets)
			for i in range(min(len(eligible_targets), self.get_stat('num_targets', base=10))):
				teleport_point = self.caster.level.get_summon_point(x, y)
				if teleport_point:
					yield self.caster.level.act_move(eligible_targets[i], teleport_point.x, teleport_point.y, teleport=True)
					self.caster.level.show_effect(eligible_targets[i].x, eligible_targets[i].y, Tags.Translocation)

	def _do_void_teleport(self):
		for unit in self.owner.level.get_units_in_los(self.caster):
			if are_hostile(self.owner, unit):
				unit.deal_damage(self.get_stat('max_charges'), Tags.Arcane, self)

	def _do_blink_burst(self, start_loc, x, y):
		dtype = Tags.Lightning if self.get_stat('lightning_blink') else Tags.Dark
		damage = math.ceil(2*distance(start_loc, Point(x, y)))
		for stage in Burst(self.caster.level, Point(x, y), 3):
			for point in stage:
				if point == Point(x, y):
					continue
				self.caster.level.deal_damage(point.x, point.y, damage, dtype, self)

	def _do_dispersal(self, p):
		disperse = self.caster.get_or_make_spell(DispersalSpell)
		self.caster.level.act_cast(self.caster, disperse, p.x, p.y, pay_costs=False)

	def _do_thunder(self):
		tstrike = self.caster.get_or_make_spell(ThunderStrike)
		targets = [u for u in self.owner.level.units if tstrike.can_cast(u.x, u.y) and are_hostile(u, self.caster)]
		random.shuffle(targets)
		targets.sort(key=lambda u: distance(u, self.caster))
		for t in targets[:self.get_stat('num_targets', base=2)]:
			self.caster.level.act_cast(self.caster, tstrike, t.x, t.y, pay_costs=False)

	def cast(self, x, y):
		start_loc = Point(self.caster.x, self.caster.y)

		self.caster.level.show_effect(self.caster.x, self.caster.y, Tags.Translocation)
		p = self.caster.level.get_summon_point(x, y)
		if p:
			yield self.caster.level.act_move(self.caster, p.x, p.y, teleport=True)
			self.caster.level.show_effect(self.caster.x, self.caster.y, Tags.Translocation)
			if self.get_stat('group_teleport'):
				yield from self._do_group_teleport(x, y)

		if self.get_stat('void_teleport'):
			self._do_void_teleport()

		if self.get_stat('lightning_blink') or self.get_stat('dark_blink'):
			self._do_blink_burst(start_loc, x, y)

		if self.get_stat('dispersal'):
			self._do_dispersal(p)

		if self.get_stat('thunder'):
			self._do_thunder()

	def get_ai_target(self):
		points = [p for p in self.owner.level.get_points_in_ball(self.owner.x, self.owner.y, self.get_stat('range'))]
		points = [p for p in points if self.can_cast(p.x, p.y)]

		if not points:
			return None

		return random.choice(points)

from .DispersalSpell import DispersalSpell
from .ThunderStrike import ThunderStrike

