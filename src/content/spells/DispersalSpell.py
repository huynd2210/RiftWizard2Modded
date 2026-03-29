from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class DispersalSpell(Spell):

	def on_init(self):
		self.range = 6
		self.max_charges = 15
		self.name = "Disperse"
		self.tags = [Tags.Arcane, Tags.Sorcery, Tags.Translocation]
		self.can_target_self = False
		self.radius = 4
		self.level = 2

		self.upgrades['warpdagger'] = (1, 3, "Violent Warp", "Casts Magic Missile on all teleported enemy units")
		self.upgrades['sheilds'] = (1, 2, "Protective Warp", "Teleported allied units in the radius gain 3 SH")

	def get_description(self):
		return ("Teleport all units in a [{radius}_tile:radius] radius to random locations\n"
				"The caster is unaffected.").format(**self.fmt_dict())

	def get_impacted_tiles(self, x, y):
		return self.caster.level.get_points_in_ball(x, y, self.get_stat('radius'))

	def _is_valid_target(self, target):
		return target and target != self.caster and target.can_teleport

	def _get_possible_points(self, target):
		possible_points = []
		for i in range(len(self.caster.level.tiles)):
			for j in range(len(self.caster.level.tiles[i])):
				if self.caster.level.can_stand(i, j, target):
					possible_points.append(Point(i, j))
		return possible_points

	def _do_warp_dagger(self, target):
		if are_hostile(self.caster, target) and self.get_stat('warpdagger'):
			magic_missile = self.owner.get_spell(MagicMissile)
			if not magic_missile:
				magic_missile = MagicMissile()
				magic_missile.caster = self.caster
				magic_missile.owner = self.owner
			yield from magic_missile.cast(target.x, target.y)

	def _do_shields(self, target):
		if not are_hostile(self.caster, target) and self.get_stat('sheilds'):
			target.add_shields(3)

	def cast(self, x, y):
		for target in self.caster.level.get_units_in_ball(Point(x, y), self.get_stat('radius')):
			if not self._is_valid_target(target):
				continue

			self.caster.level.show_effect(target.x, target.y, Tags.Translocation)
			yield 

			# Calc possible points directly before moving with no yields in between to gaurantee that the point remains valid when we teleport
			possible_points = self._get_possible_points(target)
			if not possible_points:
				return

			target_point = random.choice(possible_points)

			self.caster.level.act_move(target, target_point.x, target_point.y, teleport=True)
			yield
			self.caster.level.show_effect(target.x, target.y, Tags.Translocation)

			yield from self._do_warp_dagger(target)
			self._do_shields(target)

from .MagicMissile import MagicMissile
from .Teleport import Teleport

