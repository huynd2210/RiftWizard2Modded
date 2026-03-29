from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class HolyFlame(Spell):

	def on_init(self):
		self.name = "Holy Fire"

		self.tags = [Tags.Fire, Tags.Holy, Tags.Sorcery]

		self.max_charges = 7

		self.damage = 22
		self.duration = 3
		self.lightning = 0
		self.cascade_range = 0
		self.radius = 2

		self.range = 7

		self.upgrades['holy_smite'] = (1, 2, "Holy Smite", "Holy Fire deals additional lightning damage on the center tile.")
		self.upgrades['divine_blaze'] = (1, 4, "Divine Blaze", "Holy Fire casts your Blazerip spell.")
		self.upgrades['heaven_call'] = (1, 4, "Heaven Call", "If Holy Fire kills a unit, gain a charge of Call Seraph.") #Changed to max of one recharge / turn for balance purposes

		self.level = 3

	def get_description(self):
		return ("Deal [{damage}_fire:fire] damage in a vertical line and [{damage}_holy:holy] damage in a horizontal line.\n"
				"[Stun] [demon] and [undead] units in the affected area.").format(**self.fmt_dict())

	def get_impacted_tiles(self, x, y):
		rad = self.get_stat('radius')
		for i in range(-rad, rad + 1):
			yield Point(x+i, y)
			if i != 0:
				yield Point(x, y+i)
		if self.get_stat('divine_blaze'):
			blazerip_spell = self.caster.get_or_make_spell(Blazerip)
			for p in blazerip_spell.get_impacted_tiles(x, y):
				yield p

	def cast(self, x, y):
		killed = False
		cur_target = Point(x, y)
		dtypes = [Tags.Holy, Tags.Fire]
		if self.get_stat('lightning'):
			dtypes.append(Tags.Lightning)

		rad = self.get_stat('radius')
		for i in range(y - rad, y + rad + 1):
			if not self.caster.level.is_point_in_bounds(Point(x, i)):
				continue

			unit = self.caster.level.get_unit_at(x, i)
			self.caster.level.deal_damage(x, i, self.get_stat('damage'), Tags.Fire, self)
			if unit and unit.is_alive() and (Tags.Demon in unit.tags or Tags.Undead in unit.tags):
				unit.apply_buff(Stun(), self.get_stat('duration'))
			elif self.get_stat('heaven_call') and unit and not unit.is_alive():
				killed = True

			yield

		for i in range(2):
			yield

		for i in range(x - rad, x + rad + 1):
			if not self.caster.level.is_point_in_bounds(Point(i, y)):
				continue

			unit = self.caster.level.get_unit_at(i, y)
			self.caster.level.deal_damage(i, y, self.get_stat('damage'), Tags.Holy, self)
			if unit and (Tags.Demon in unit.tags or Tags.Undead in unit.tags):
				unit.apply_buff(Stun(), self.get_stat('duration'))
			elif self.get_stat('heaven_call') and unit and not unit.is_alive():
				killed = True
			yield

		for i in range(2):
			yield

		#Max recharge once per cast instead of every kill, for balance purposes
		if killed: 
			seraph_spell = self.caster.get_spell(SummonSeraphim)
			if seraph_spell:
				seraph_spell.cur_charges += 1
				seraph_spell.cur_charges = min(seraph_spell.cur_charges, seraph_spell.get_stat('max_charges'))
				

		if self.get_stat('divine_blaze'):
			blazerip_spell = self.caster.get_or_make_spell(Blazerip)
			for _ in self.caster.level.act_cast(self.caster, blazerip_spell, x, y, pay_costs=False, queue=False):
				yield

		if self.get_stat('holy_smite'):
			self.caster.level.deal_damage(x, y, self.damage, Tags.Lightning, self)
			yield

from .Blazerip import Blazerip
from .SummonSeraphim import SummonSeraphim

