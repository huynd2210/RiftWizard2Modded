from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class VoidRip(Spell):

	def on_init(self):
		self.name = "Aether Swap"
		self.range = 7

		self.max_charges = 8
		self.damage = 16
		self.level = 3

		self.upgrades['petrify'] = (1, 3, "Petrification", "Casts your Petrify on the target.")
		self.upgrades['requires_los'] = (-1, 4, "Blindcasting", "Aether Swap can be cast without line of sight")
		self.upgrades['quick_cast'] = (1, 3, "Quickcast", "Casting Aether Swap only takes half a turn")

		self.tags = [Tags.Arcane, Tags.Translocation, Tags.Sorcery]

	def get_description(self):
		return ("Swap places with target unit.\n"
				"That unit takes [{damage}_arcane:arcane] damage.\n"
				"Cannot target [arcane] immune units.").format(**self.fmt_dict())

	def can_cast(self, x, y):
		unit = self.caster.level.get_unit_at(x, y)
		if not unit:
			return False

		if unit == self.caster:
			return False
		
		if unit.resists[Tags.Arcane] >= 100:
			return False
		
		if not unit.can_teleport():
			return False

		# Ensure the caster can go where he is trying to go
		if not self.caster.level.can_stand(x, y, self.caster, check_unit=False):
			return False

		# Ensure that the target can stand where its getting swapped to (prevent flying crash)
		if not self.owner.level.can_stand(self.caster.x, self.caster.y, unit, check_unit=False):
			return False
		return Spell.can_cast(self, x, y)

	def cast_instant(self, x, y):
		target = self.caster.level.get_unit_at(x, y)
		
		# Fizzle if attempting to cast on non walkable tile
		if self.caster.level.can_move(self.caster, x, y, teleport=True, force_swap=True):
			self.caster.level.act_move(self.caster, x, y, teleport=True, force_swap=True)	
			
		if target:
			target.deal_damage(self.get_stat('damage'), Tags.Arcane, self)
			if self.get_stat('petrify') and target:
				petrify_spell = self.caster.get_or_make_spell(PetrifySpell)
				self.caster.level.act_cast(self.caster, petrify_spell, target.x, target.y, pay_costs=False, instant=True)

from .PetrifySpell import PetrifySpell

