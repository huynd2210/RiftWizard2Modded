from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class DevourFlesh(Spell):

	def on_init(self):
		self.tags = [Tags.Blood]
		self.name = "Devour Flesh"
		self.max_charges = 4
		self.level = 3
		self.range = 1
		self.melee = True

		self.upgrades['control'] = (1, 1, "Controlled Appetite", "Instead of killing the target, only steal as much HP as you are missing.")
		self.upgrades['heal_allies'] = (1, 2, "Mass Feeding", "Also heal allies in a 2 tile radius.") #same value?
		self.upgrades['charred_flesh'] = (1, 5, "Charred Flesh", "Slain Living units are raised as Burning Skeletons.") #Added Living requirement due to raise_skeleton(), can change to normal summon to remove req

	def get_description(self):
		return "Devour an allied [living] unit to heal yourself for its current hp."

	def can_cast(self, x, y):
		unit = self.owner.level.get_unit_at(x, y)
		if not unit:
			return False
		if are_hostile(unit, self.caster):
			return False
		if not Tags.Living in unit.tags:
			return False
		return Spell.can_cast(self, x, y)

	def cast_instant(self, x, y):
		unit = self.owner.level.get_unit_at(x, y)
		if not unit:
			return False

		healing_dealt = 0
		max_steal = self.caster.max_hp - self.caster.cur_hp
		if max_steal < unit.cur_hp and self.get_stat('control'):
			unit.cur_hp -= max_steal
			healing_dealt = self.owner.deal_damage(-max_steal, Tags.Heal, self)

		else:
			healing_dealt = self.owner.deal_damage(-unit.cur_hp, Tags.Heal, self)

			self.owner.level.show_effect(unit.x, unit.y, Tags.Physical)

			unit.kill()

		if self.get_stat('heal_allies'):
			elligible_units = [u for u in self.caster.level.get_units_in_ball(Point(x, y), 2) if u != self.caster and not are_hostile(self.caster, u)]
			for u in elligible_units:
				self.caster.level.deal_damage(u.x, u.y, healing_dealt, Tags.Heal, self)
		
		if unit and not unit.is_alive() and self.get_stat('charred_flesh'):
			s = raise_skeleton(self.caster, unit, source=self)
			if s:
				BossSpawns.apply_modifier(BossSpawns.Flametouched, s)


