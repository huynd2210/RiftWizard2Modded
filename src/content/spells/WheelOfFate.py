from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class WheelOfFate(Spell):

	def on_init(self):
		self.name = "Wheel of Death"
		self.damage = 200
		self.range = 0
		self.tags = [Tags.Dark, Tags.Sorcery]
		self.element = Tags.Dark
		self.level = 4
		self.max_charges = 12

		self.upgrades['max_charges'] = (3, 4)
		#self.upgrades['cascade'] = (1, 7, "Death Roulette", "On kill, gain a Roulette stack for 4 turns.\nWheel of death hits an additional enemy for each Roulette stack you have at cast time.")
		self.upgrades['cheater'] = (1, 4, "Cheat Fate", "Death Roulette avoids shielded and dark immune enemies, and weights its target selection by current resistance adjusted hitpoints instead of uniformly.")

	def cast(self, x, y):
		
		num_targets = 1 + len([b for b in self.owner.buffs if isinstance(b, DeathrouletteStack)])
		prev_hit = set()

		for i in range(num_targets):
			valid_targets = [u for u in self.caster.level.units if self.caster.level.are_hostile(self.caster, u) and u not in prev_hit]
			if not valid_targets:
				return

			if self.get_stat('cheater'):
				preferred_targets = [t for t in valid_targets if t.resists[Tags.Dark] < 100]
				more_preferred_targest = [t for t in preferred_targets if not t.shields]

				if more_preferred_targest:
					valid_targets = more_preferred_targest
				elif preferred_targets:
					valid_targets = preferred_targets

			if not self.get_stat('cheater'):
				target = random.choice(valid_targets)
			else:
				weights = [max(0, t.cur_hp * (100 - t.resists[Tags.Dark])) for t in valid_targets]
				if sum(weights) > 0:
					target = random.choices(valid_targets, weights=weights, k=1)[0]
				else:
					target = random.choice(valid_targets)

			prev_hit.add(target)
			target.deal_damage(self.get_stat('damage'), self.element, self)
			if self.get_stat('cascade') and not target.is_alive():
				self.owner.apply_buff(DeathrouletteStack(), self.get_stat('duration', 10))
			self.owner.level.show_path_effect(self.owner, target, Tags.Dark, minor=True)
			for i in range(3):
				yield

	def get_description(self):
		return "Deal [{damage}_dark:dark] damage to a random enemy unit.".format(**self.fmt_dict())

from .DeathrouletteStack import DeathrouletteStack

