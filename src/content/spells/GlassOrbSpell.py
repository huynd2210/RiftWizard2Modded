from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns

from .OrbSpell import OrbSpell




class GlassOrbSpell(OrbSpell):

	def on_init(self):
		self.name = "Glass Orb"
		
		self.minion_health = 8
		self.duration = 2
		self.level = 3
		self.max_charges = 5
		self.radius = 3
		self.range = 9

		self.tags = [Tags.Arcane, Tags.Orb, Tags.Conjuration]

		self.upgrades['petrification'] = (1, 3, "Petrification Orb", "Casts your petrify every turn.")
		self.upgrades['shards'] = (1, 3, "Orb Shards", "Each turn the orb shoots out two glass shards that deal [16_physical:physical] damage to random enemies in LOS")
		self.upgrades['refraction'] = (1, 4, "Enchantment Refraction", "Glass orb recasts any self-targeted [enchantment] spell you cast.")

	def get_description(self):
		return ("Summon a glass orb next to the caster.\n"
				"Each turn the orb inflicts [glassify] on enemy units in a [{radius}_tile:radius] area.\n"
				+ text.glassify_desc + "\n" + 
				"The orb has no will of its own, each turn it will float one tile towards the target.\n"
				"The orb can be destroyed by physical damage.").format(**self.fmt_dict())

	def on_make_orb(self, orb):
		orb.resists[Tags.Physical] = -100
		orb.shields = 9

		if self.get_stat('refraction'):
			orb.apply_buff(GlassRefractionBuff())

	def on_orb_move(self, orb, next_point):
		for p in orb.level.get_points_in_ball(next_point.x, next_point.y, self.get_stat('radius')):
			unit = orb.level.get_unit_at(p.x, p.y)
			if not unit:
				orb.level.show_effect(p.x, p.y, Tags.Glassification)
			
			if unit and unit != orb and unit != self.caster:
				if not are_hostile(orb, unit) and self.get_stat('shield'):
					if unit.shields < 3:
						unit.add_shields(1)
				elif are_hostile(orb, unit):
					unit.apply_buff(GlassPetrifyBuff(), self.get_stat('duration'))
					if self.get_stat('petrification') and unit:
						petrify_spell = self.caster.get_or_make_spell(PetrifySpell)
						self.caster.level.act_cast(self.caster, petrify_spell, unit.x, unit.y, pay_costs=False, instant=True)
		
		if self.get_stat('shards'):
			elligible_targets = [u for u in self.caster.level.get_units_in_los(Point(next_point.x, next_point.y)) if are_hostile(u, self.caster)]
			
			for i in range(min(2, len(elligible_targets))):
				unit = elligible_targets[i]
				for point in Bolt(self.caster.level, orb, elligible_targets[i]):
					self.caster.level.projectile_effect(point.x, point.y, proj_name="glassification", proj_origin=next_point, proj_dest=unit)
				unit.deal_damage(self.get_stat('damage', base=16), Tags.Physical, self)

	def on_orb_collide(self, orb, next_point):
		orb.level.show_effect(next_point.x, next_point.y, Tags.Physical)
		yield

	def on_orb_walk(self, orb):
		for stage in Burst(orb.level, orb, self.get_stat('radius') * 2):
			for point in stage:
				unit = orb.level.get_unit_at(point.x, point.y)
				
				if unit:
					if not are_hostile(orb, unit) and self.get_stat('shield'):
						if unit.shields < 3:
							unit.add_shields(1)
					else:
						unit.apply_buff(GlassPetrifyBuff(), self.get_stat('duration') * 2)
				# Todo- some glassier effect?
				orb.level.show_effect(point.x, point.y, Tags.Arcane)
			yield

from .GlassRefractionBuff import GlassRefractionBuff
from .PetrifySpell import PetrifySpell

