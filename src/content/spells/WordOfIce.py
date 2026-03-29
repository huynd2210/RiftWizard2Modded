from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class WordOfIce(Spell):

	def on_init(self):
		self.name = "Word of Ice"
		self.level = 7
		self.tags = [Tags.Ice, Tags.Word]
		self.max_charges = 1
		self.duration = 5
		self.damage = 50
		self.range = 0

		self.upgrades['echo'] = (1, 5, "Echoing Ice", "Auto recast in 10 turns.")
		self.upgrades['endless_ice'] = (1, 5, "Endless Ice", "Gain a charge of all other ice spells on cast.")
		self.upgrades['word_of_wind'] = (1, 7, "Word of Wind", "Casts your Chill Wind on up to [3:num_targets] enemies.")

	def cast(self, x, y, is_echo=False):
		if self.get_stat('echo') and not is_echo:
			self.caster.apply_buff(EchoCast(self), 10)
		
		if self.get_stat('endless_ice'):
			eligible_spells = [s for s in self.caster.spells if Tags.Ice in s.tags and s != self]
			for s in eligible_spells:
				s.cur_charges = min(s.cur_charges + 1, s.get_stat('max_charges'))
		
		if self.get_stat('word_of_wind'):
			eligible_targets = [u for u in self.caster.level.units if are_hostile(self.caster, u)]
			if eligible_targets:
				random.shuffle(eligible_targets)
				for i in range(min(self.get_stat('num_targets', base=3), len(eligible_targets))):
					chill_wind = self.caster.get_or_make_spell(IceWind)
					self.caster.level.act_cast(self.caster, chill_wind, eligible_targets[i].x, eligible_targets[i].y,  pay_costs=False, instant=True)
		
		units = [u for u in self.caster.level.units if are_hostile(u, self.caster)]
		random.shuffle(units)
		for u in units:
			u.apply_buff(FrozenBuff(), self.get_stat('duration'))
			if Tags.Fire in u.tags:
				u.deal_damage(self.get_stat('damage'), Tags.Ice, self)
			if random.random() < .3:
				yield

	def get_impacted_tiles(self, x, y):
		return [u for u in self.caster.level.units if are_hostile(u, self.caster) and (u.resists[Tags.Ice] < 100 or Tags.Fire in u.tags)]

	def get_description(self):
		return ("All non [ice] immune enemies are [frozen] for [{duration}_turns:duration].\n"
				"Deals [{damage}_ice:ice] damage to all fire units.").format(**self.fmt_dict())

from .EchoCast import EchoCast
from .IceWind import IceWind

