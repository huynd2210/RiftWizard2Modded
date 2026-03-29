from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class ArchonLightning(Spell):

	def on_init(self):
		self.name = "Archon Lightning"
		self.description = "Beam attack\nShields allies in the Aoe"
		self.damage_type = Tags.Lightning

	def handle_point(self, x, y):
		unit = self.caster.level.get_unit_at(x, y)
		if unit and not are_hostile(unit, self.caster):
			unit.add_shields(1)
			if self.get_stat('healing'):
				self.caster.level.deal_damage(unit.x, unit.y, -self.get_stat('damage'), Tags.Heal, self)
		else:
			self.caster.level.deal_damage(x, y, self.get_stat('damage'), Tags.Lightning, self)
			if self.get_stat('storm_archon'):
				self.caster.level.deal_damage(x, y, self.get_stat('damage'), Tags.Ice, self)

	def cast_instant(self, x, y):
		for p in self.caster.level.get_points_in_line(self.caster, Point(x, y), find_clear=True)[1:]:
			self.handle_point(p.x, p.y)
		
		if self.get_stat('cascade'):
			eligible_units = self.caster.level.get_units_in_ball(Point(x, y), self.get_stat('range')) #Assumed cascade range is same as range, lmk if you want me to change this
			eligible_units = [u for u in eligible_units if are_hostile(u, self.caster)]
			
			if eligible_units:
				unit = random.choice(eligible_units)
				for p in self.caster.level.get_points_in_line(Point(x, y), unit, find_clear=True)[1:]:
					self.handle_point(p.x, p.y)


