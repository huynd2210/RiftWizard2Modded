from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class UnderworldPortal(Spell):

	def on_init(self):
		self.requires_los = False
		self.range = 99
		self.name = "Underworld Passage"
		self.max_charges = 3
		self.tags = [Tags.Dark, Tags.Sorcery, Tags.Translocation]
		self.level = 3
		self.imps_summoned = 0

		self.upgrades['quick_cast'] = (1, 2, "Quickcast", "Casting underworld passage only takes half a turn")
		self.upgrades['summon_rockworms'] = (1, 3, "Tremorsensitivity", "Summons 2 Rockworms on each end.")

	def get_description(self):
		return ("Teleport to any tile adjacent to a chasm.\n"
				"Can only be cast while adjacent to a chasm.")

	def can_cast(self, x, y):
		
		if not self.caster.level.can_stand(x, y, self.caster):
			return False

		for center in [self.caster, Point(x, y)]:
			next_to_chasm = False
			for p in self.caster.level.get_points_in_ball(center.x, center.y, 1.5, diag=True):
				if self.caster.level.tiles[p.x][p.y].is_chasm:
					next_to_chasm = True
					break
			if not next_to_chasm:
				return False
		return Spell.can_cast(self, x, y)

	def cast_instant(self, x, y):

		old_loc = Point(self.caster.x, self.caster.y)
		self.caster.level.act_move(self.caster, x, y, teleport=True)

		if self.get_stat('summon_rockworms'):
			for p in [old_loc, self.caster]:
				for i in range(2):
					self.summon(RockWurm(), target=p)

		for point in [old_loc, self.caster]:
			for i in range(self.get_stat('imps_summoned')):
				p = self.caster.level.get_summon_point(point.x, point.y, sort_dist=False)
				if p:
					imp = random.choice([FireImp(), SparkImp(), IronImp()])
					imp.max_hp += self.get_stat('minion_health')
					imp.spells[0].damage += self.get_stat('minion_damage')
					imp.team = self.caster.team
					self.summon(imp, p)

	def get_extra_examine_tooltips(self):
		return [self.spell_upgrades[0], self.spell_upgrades[1], RockWurm()]

from .Teleport import Teleport

