from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class IceWind(Spell):

	def on_init(self):
		self.name = "Chill Wind"

		self.level = 5
		self.tags = [Tags.Ice, Tags.Sorcery]

		self.max_charges = 2

		self.damage = 21
		self.duration = 6

		self.range = RANGE_GLOBAL
		self.requires_los = False

		self.damage_dealt = 0

		self.upgrades['refresh_conjuration'] = (1, 3, "Ice Guardians", "For each 100 damage dealt by a single cast, gain a charge of a random ice conjuration spell.")
		self.upgrades['mirror'] = (1, 4, "Dual Wind", "Chill Wind also affects a symettric area behind the caster.")
		self.upgrades['cast_blazerip'] = (1, 7, "Arcane Storm", "On kill, Chill Wind casts your Blazerip spell.")

	def get_description(self):
		return ("Deals [{damage}_ice:ice] damage and inflicts [{duration}_turns:duration] of [frozen] on units in a [3_tile:radius] wide line perpendicular to the caster.").format(**self.fmt_dict())

	def cast(self, x, y):
		for p in self.get_impacted_tiles(x, y):
			unit = self.caster.level.get_unit_at(p.x, p.y)
			self.damage_dealt += self.caster.level.deal_damage(p.x, p.y, self.get_stat('damage'), Tags.Ice, self)
			if unit:
				if unit.is_alive():
					unit.apply_buff(FrozenBuff(), self.get_stat('duration'))
				elif self.get_stat('cast_blazerip'):
					blazerip_spell = self.caster.get_or_make_spell(Blazerip)
					self.caster.level.act_cast(self.caster, blazerip_spell, p.x, p.y, pay_costs=False, instant=True)
			if random.random() < .4:
				yield

		if self.get_stat('refresh_conjuration'):
			while self.damage_dealt >= 100:

				self.damage_dealt -= 100
				eligible_spells = self.caster.spells
				eligible_spells = [s for s in eligible_spells if Tags.Ice in s.tags and Tags.Conjuration in s.tags]
				eligible_spells = [s for s in eligible_spells if s.cur_charges < s.get_stat('max_charges')]

				if eligible_spells:
					s = random.choice(eligible_spells)
					s.cur_charges += 1

	def get_impacted_tiles(self, x, y):
		line = self.caster.level.get_perpendicular_line(self.caster, Point(x, y))
		result = set()
		for p in line:
			for q in self.caster.level.get_points_in_rect(p.x-1, p.y-1, p.x+1, p.y+1):
				result.add(q)
		if self.get_stat('mirror'):
			mirrored_line = self.caster.level.get_perpendicular_line(self.caster, Point(2*self.caster.x-x, 2*self.caster.y-y))
			for p in mirrored_line:
				for q in self.caster.level.get_points_in_rect(p.x-1, p.y-1, p.x+1, p.y+1):
					result.add(q)
		return result

from .Blazerip import Blazerip

