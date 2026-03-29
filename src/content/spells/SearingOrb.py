from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns

from .OrbSpell import OrbSpell




class SearingOrb(OrbSpell):

	def on_init(self):
		self.name = "Searing Orb"

		self.minion_damage = 3
		self.minion_health = 8
		self.max_charges = 3
		self.level = 6
		self.range = 9

		self.radius = 3

		self.tags = [Tags.Fire, Tags.Orb, Tags.Conjuration]

		self.upgrades['explosive'] = (1, 2, "Explosive Orb", "Searing Orb casts your Flameburst on expiration.")
		self.upgrades['melt_walls'] = (1, 4, "Matter Melting", "Searing Orb can melt and be cast through walls")
		#changed the functionality of this upgrade a bit, it was pretty powerful so I tried making it more situational but also more rewarding. What do you think?
		self.upgrades['flame_rift'] = (1, 5, "Flame Rift", "For each 20 damage dealt by an orb, summon a flame rift for [10_turns:minion_duration] near the orb.") 

	def get_description(self):
		return ("Summon a searing orb next to the caster.\n"
				"The orb deals [{minion_damage}_fire:fire] damage each turn to all units in line of sight.\n"
				"The caster is immune to this damage.\n"
				"The orb has no will of its own, each turn it will float one tile towards the target.\n"
				"The orb can be destroyed by ice damage.").format(**self.fmt_dict())

	def on_make_orb(self, orb):
		orb.resists[Tags.Ice] = 0
		if self.get_stat('flame_rift'):
			orb.apply_buff(FlameRiftSummonBuff(self))

	def on_orb_move(self, orb, next_point):
		damage = self.get_stat('minion_damage')
		for u in orb.level.get_units_in_los(next_point):
			if u == self.caster:
				continue
			if u == orb:
				continue
			dmg_dealt = u.deal_damage(damage, Tags.Fire, self)
			if self.get_stat('flame_rift'):
				buff = orb.get_buff(FlameRiftSummonBuff)
				if buff:
					buff.dmg_dealt += dmg_dealt

	def on_orb_collide(self, orb, next_point):
		orb.level.show_effect(next_point.x, next_point.y, Tags.Fire)
		if self.get_stat('explosive'):
			flameburst_spell = self.caster.get_or_make_spell(FlameBurstSpell)
			for _ in self.caster.level.act_cast(orb, flameburst_spell, next_point.x, next_point.y, pay_costs=False, queue=False):
				yield
		yield

from .FlameBurstSpell import FlameBurstSpell
from .FlameRiftSummonBuff import FlameRiftSummonBuff

