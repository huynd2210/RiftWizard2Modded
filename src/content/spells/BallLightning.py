from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns

from .OrbSpell import OrbSpell




class BallLightning(OrbSpell):

	def on_init(self):
		self.name = "Ball Lightning"

		self.num_targets = 3
		self.minion_damage = 6
		self.minion_health = 12

		self.level = 5
		self.range = 9
		self.max_charges = 4

		self.tags = [Tags.Orb, Tags.Lightning, Tags.Conjuration]

		self.upgrades['final_burst'] = (1, 4, "Final Burst", "Casts your Arc Lightning when it dies.")
		self.upgrades['drakebirth'] = (1, 4, "Drakebirth", "Casts your Lightning Drake when it dies.")
		self.upgrades['pyrostatics'] = (1, 7, "Pyrostatics", "Instead of beams of lightning, fires your Pyrostatic Pulse.")

	def get_description(self):
		return ("Summon a lighting orb next to the caster.\n"
				"Each turn the orb fires [{num_targets}_beams:num_targets] of electricity at random enemy units in line of sight. The beams deal [{minion_damage}_lightning:lightning] damage.\n"
				"The orb has no will of its own, each turn it will float one tile towards the target.\n"
				"The orb can be destroyed by lightning damage.").format(**self.fmt_dict())

	def on_make_orb(self, orb):
		orb.resists[Tags.Lightning] = 0

	def on_orb_walk(self, orb):
		targets = [u for u in orb.level.get_units_in_los(orb) if are_hostile(u, self.caster) and (Tags.Construct in u.tags or Tags.Lightning in u.tags)]

		for t in targets:
			pull(t, orb, 3)
			t.deal_damage(self.get_stat('minion_damage'), Tags.Physical, self)
			yield

	def on_orb_move(self, orb, next_point):
		targets = [u for u in orb.level.get_units_in_los(next_point) if are_hostile(u, self.caster)]
		random.shuffle(targets)
		for i in range(self.get_stat('num_targets')):
			if not targets:
				break
			target = targets.pop()
			
			if self.get_stat('pyrostatics'):
				pyrostatic_pulse = PyrostaticPulse()
				
				# Pull stats from wizard, but shoot the beam from the orb
				pyrostatic_pulse.statholder = self.caster
				pyrostatic_pulse.caster = orb
				pyrostatic_pulse.owner = orb

				self.caster.level.act_cast(orb, pyrostatic_pulse, target.x, target.y, pay_costs=False)
			for p in orb.level.get_points_in_line(next_point, target, find_clear=True)[1:]:
				if orb.level.get_unit_at(p.x, p.y) == orb:
					continue
				orb.level.deal_damage(p.x, p.y, self.get_stat('minion_damage'), Tags.Lightning, self)

	def on_orb_collide(self, orb, next_point):
		orb.level.show_effect(next_point.x, next_point.y, Tags.Lightning)
		if self.get_stat('final_burst'):
			arc_lightning = self.caster.get_or_make_spell(ArcLightning)
			self.caster.level.act_cast(orb, arc_lightning, next_point.x, next_point.y, pay_costs=False)
		if self.get_stat('drakebirth'):
			lightning_drake = self.caster.get_or_make_spell(SummonStormDrakeSpell)
			self.caster.level.act_cast(orb, lightning_drake, next_point.x, next_point.y, pay_costs=False)
		yield

from .ArcLightning import ArcLightning
from .PyrostaticPulse import PyrostaticPulse
from .SummonStormDrakeSpell import SummonStormDrakeSpell

