from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class PyrostaticPulse(Spell):

	def on_init(self):
		self.name = "Pyrostatic Pulse"
		self.level = 2

		self.damage = 16

		self.max_charges = 9
		self.range = 6
		self.tags = [Tags.Fire, Tags.Lightning, Tags.Sorcery]

		self.upgrades['chaos'] = (1, 3, "Chaos Pulse", "Add a physical damage layer.")
		self.upgrades['lesser_cascade'] = (1, 4, "Crackle Cascade", "[Lightning:lightning] damage arcs to [2:num_targets] enemy units in line of sight.")
		self.upgrades['greater_cascade'] = (1, 6, "Forking Cascade", "Secondary beams triggered from the target to up to [2:num_targets] random enemies in line of sight of the target.")

	def get_description(self):
		return ("Deal [{damage}_fire:fire] damage in a beam.\n"
				"Deal [{damage}_lightning:lightning] damage to tiles adjacent to the beam.").format(**self.fmt_dict())

	def get_impacted_tiles(self, x, y):
		center_beam = self.caster.level.get_points_in_line(self.caster, Point(x, y), find_clear=True)[1:]
		side_beam = []
		physical_beam = []
		for p in center_beam:
			for q in self.caster.level.get_points_in_ball(p.x, p.y, 1.5):
				if q.x == self.caster.x and q.y == self.caster.y:
					continue
				if q not in center_beam and q not in side_beam:
					side_beam.append(q)
		
		for p in side_beam:
			for q in self.caster.level.get_points_in_ball(p.x, p.y, 1.5):
				if q.x == self.caster.x and q.y == self.caster.y:
					continue
				if self.get_stat('chaos') and q not in center_beam and q not in side_beam and q not in physical_beam:
					physical_beam.append(q)
		return center_beam + side_beam + physical_beam

	def cast(self, x, y, fork_point=None):

		# Build the beams
		start = fork_point if fork_point else self.caster

		center_beam = self.caster.level.get_points_in_line(start, Point(x, y), find_clear=True)[1:]
		side_beam = []
		physical_beam = []

		for p in center_beam:
			for q in self.caster.level.get_points_in_ball(p.x, p.y, 1.5):
				if q.x == self.caster.x and q.y == self.caster.y:
					continue
				if q not in center_beam and q not in side_beam:
					side_beam.append(q)

		for p in side_beam:
			for q in self.caster.level.get_points_in_ball(p.x, p.y, 1.5):
				if q.x == self.caster.x and q.y == self.caster.y:
					continue
				if self.get_stat('chaos') and q not in center_beam and q not in side_beam and q not in physical_beam:
					physical_beam.append(q)

		lightning_cascades = []

		for p in center_beam:
			self.caster.level.deal_damage(p.x, p.y, self.get_stat('damage'), Tags.Fire, self)

		yield

		for p in side_beam:
			unit = self.caster.level.get_unit_at(p.x, p.y)
			if unit:
				lightning_cascades.append(unit)
			self.caster.level.deal_damage(p.x, p.y, self.get_stat('damage'), Tags.Lightning, self)

		yield

		for p in physical_beam:
			self.caster.level.deal_damage(p.x, p.y, self.get_stat('damage'), Tags.Physical, self)
		
		yield

		if self.get_stat('greater_cascade') and fork_point is None:
			elligible_targets = [u for u in self.caster.level.get_units_in_los(Point(x, y)) if are_hostile(u, self.caster)]
			random.shuffle(elligible_targets)
			for t in elligible_targets[:self.get_stat('num_targets', 2)]:
				self.owner.level.queue_spell(self.cast(t.x, t.y, fork_point=Point(x, y)))

		if self.get_stat('lesser_cascade'):
			for p in lightning_cascades:
				elligible_targets = [u for u in self.caster.level.get_units_in_los(p) if are_hostile(u, self.caster)]
				cascades = []
				if elligible_targets:
					for i in range(min(self.get_stat('num_targets', base=2), len(elligible_targets))):
						targ = random.choice(elligible_targets)
						cascades.append(targ)
						line = self.caster.level.get_points_in_line(p, targ)
						for q in line:
							self.caster.level.deal_damage(q.x, q.y, 0, Tags.Lightning, self)
						self.caster.level.deal_damage(q.x, q.y, self.get_stat('damage'), Tags.Lightning, self)

	def cast_instant(self, x, y):
		self.do_spell(self.caster, Point(x, y))


