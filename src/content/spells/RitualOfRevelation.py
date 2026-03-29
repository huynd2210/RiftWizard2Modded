from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class RitualOfRevelation(Spell):

	def on_init(self):
		self.name = "Ritual of Revelation"
		self.tags = [Tags.Holy, Tags.Blood]
		self.level = 8
		self.max_charges = 1
		self.hp_cost = 77

		self.max_channel = 7

		self.range = 0

		self.num_summons = 7
		self.num_targets = 3

		# Mechanic - summon ever increasing numbers of false prophets, then holy blast all enemies in LOS after duration finishes

		# upgrades:
		#  Start by summoning 2 seraphs?
		#  Each turn shoot holy blast at nearest enemy?
		#  num summons?

		self.upgrades['num_summons'] = (4, 7, "Holy Horde")
		self.upgrades['blasphemy'] = (1, 5, "Blasphemy", "Summoned Prophets are liches.")
		self.upgrades['arcane_revelation'] = (1, 8, "Arcane Revelation", "Also casts your Blazerip on [3:num_targets] enemies.")


	def get_description(self):
		return ("Channel the Ritual of Revelation for [{max_channel}_turns:duration].\n"
				"Each turn while you channel the ritual, Holy Fire will be cast for free on [{num_targets}:num_targets] enemy units in line of sight.\n"
				"If not enough enemy units are in line of sight, you or an ally will be targeted as well.\n"
				"Units will never be targeted more than once."
				"When the channel is complete, [{num_summons}:num_summons] False Prophets will be summoned.").format(**self.fmt_dict())

	def cast(self, x, y, channel_cast=False):
		if not channel_cast:
			self.owner.apply_buff(ChannelBuff(self.cast, Point(x, y)), self.get_stat('max_channel'))
			return

		holy_fire = self.owner.get_spell(HolyFlame)
		if not holy_fire:
			holy_fire = HolyFlame()
			holy_fire.caster = self.caster
			holy_fire.owner = self.caster

		targets = [u for u in self.caster.level.units if are_hostile(self.caster, u) and self.caster.level.can_see(self.caster.x, self.caster.y, u.x, u.y)]
		random.shuffle(targets)
		targets = targets[:self.get_stat('num_targets')]

		missing_targets = self.get_stat('num_targets') - len(targets)
		if len(targets) < self.get_stat('num_targets'):
			extra_targets = [u for u in self.caster.level.units if not are_hostile(self.caster, u) and self.caster.level.can_see(self.caster.x, self.caster.y, u.x, u.y)]
			random.shuffle(extra_targets)
			extra_targets = extra_targets[:missing_targets]
			targets.extend(extra_targets)

		for u in targets:
			for p in self.owner.level.get_points_in_line(self.owner, u)[1:-1]:
				self.owner.level.show_effect(p.x, p.y, Tags.Holy, minor=True)
			self.owner.level.act_cast(self.caster, holy_fire, u.x, u.y, pay_costs=False)
			yield

		if self.get_stat('arcane_revelation'):
			targets = [u for u in self.caster.level.get_units_in_los(self.caster) if are_hostile(u, self.caster)]
			if targets:
				random.shuffle(targets)
				for i in range(min(self.get_stat('num_targets'), len(targets))):
					for _ in self.caster.level.act_cast(self.caster, self.caster.get_or_make_spell(Blazerip), targets[i].x, targets[i].y, pay_costs=False, queue=False):
						yield
		
		# Final turn
		if not self.owner.has_buff(ChannelBuff):

			for i in range(self.get_stat('num_summons')):
				unit = FalseProphet()
				if self.get_stat('blasphemy'):
					BossSpawns.apply_modifier(BossSpawns.Lich, unit)
				apply_minion_bonuses(self, unit)
				self.summon(unit, radius=7)
				yield

from .Blazerip import Blazerip
from .HolyFlame import HolyFlame

