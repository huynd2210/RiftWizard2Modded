from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns

from .OrbSpell import OrbSpell




class VoidOrbSpell(OrbSpell):

	def on_init(self):
		self.name = "Arcane Orb"
		self.fire_edge = 0
		self.range = 9
		self.max_charges = 4

		self.minion_health = 15

		self.element = Tags.Arcane
		
		self.tags = [Tags.Arcane, Tags.Orb, Tags.Conjuration]
		self.level = 3

		self.upgrades['cast_blazerip'] = (1, 4, "Blazerip Orb", "Arcane Orb casts your Blazerip spell instead of your Magic Missile spell.")
		self.upgrades['double_shot'] = (1, 5, "Double Shot", "Arcane Orb fires twice.")
		self.upgrades['orb_walk'] = (1, 5, "Orb Detonation", "Targeting an existing arcane orb detonates it, casting your Magic Missile [12:num_targets] times.")

	def on_orb_walk(self, existing):
		# Burst

		for i in range(self.get_stat('num_targets', base=12)):
			elligible_targets = [u for u in self.caster.level.get_units_in_ball(existing, existing.spells[0].range) if are_hostile(self.caster, u)]
			elligible_targets = [u for u in elligible_targets if u in self.caster.level.get_units_in_los(existing)]
			if elligible_targets:
				u = random.choice(elligible_targets)
				for _ in self.caster.level.act_cast(existing, existing.spells[0], u.x, u.y, pay_costs=False, queue=False):
					yield

		existing.kill()

	def on_orb_move(self, orb, next_point):
		if self.get_stat('double_shot'):
			elligible_targets = [u for u in self.caster.level.get_units_in_los(orb) if are_hostile(self.caster, u)]
			if elligible_targets:
				u = random.choice(elligible_targets)
				self.caster.level.act_cast(orb, orb.spells[0], u.x, u.y, pay_costs=False, instant=True)

	def on_make_orb(self, orb):
		orb.tags.append(Tags.Arcane) #append Arcane tag
		orb.resists[Tags.Arcane] = 0
		orb.shields = 3

		if self.get_stat('cast_blazerip'):
			grant_minion_spell(Blazerip, orb, self.caster)
		else:
			grant_minion_spell(MagicMissile, orb, self.caster)

	def on_orb_collide(self, orb, next_point):
		orb.level.show_effect(next_point.x, next_point.y, Tags.Arcane)
		yield

	def get_description(self):
		return ("Summon an arcane orb next to the caster.\n"
				"The orb can cast your magic missile spell.\n"
				"The orb has no will of its own, each turn it will float one tile towards the target.\n"
				"The orb can be destroyed by arcane damage.").format(**self.fmt_dict())

from .Blazerip import Blazerip
from .MagicMissile import MagicMissile

