from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class WordOfMadness(Spell):

	def on_init(self):
		self.name = "Word of Madness"
		self.duration = 5
		self.tags = [Tags.Word, Tags.Dark, Tags.Arcane]
		self.level = 7
		self.max_charges = 1

		self.duration = 5
		self.range = 0

		self.upgrades['selective_madness'] = (1, 1, "Selective Madness", "Only heals allies.")
		self.upgrades['echo'] = (1, 5, "Echoing Madness", "Auto recast in 10 turns.")
		self.upgrades['guardians'] = (1, 6, "Guardians of Madness", "Summon [3:num_summons] mind devourers, [5:num_summons] floating eyeballs, and [6:num_summons] troublers for 10 turns at random locations.")

	def get_description(self):
		return ("[Berserk] all units except the caster for [{duration}_turns:duration].\n"
				"Deal [dark] damage to all [construct] units equal to half their current HP.\n"
				"Fully heal all [demon] and [arcane] units.").format(**self.fmt_dict())

	def get_impacted_tiles(self, x, y):
		return [u for u in self.caster.level.units if u != self.caster]

	def cast(self, x, y, is_echo=False):
		if self.get_stat('echo') and not is_echo:
			self.caster.apply_buff(EchoCast(self), 10)
		
		if self.get_stat('guardians'):
			eligible_tiles = []
			for i in range(len(self.caster.level.tiles)):
				for j in range(len(self.caster.level.tiles[0])):
					if self.caster.level.tiles[i][j].can_walk:
						eligible_tiles.append(Point(i, j))
			amt_summons = [3, 5, 6]
			summons = [MindDevourer, FloatingEye, Troubler]
			for s in range(3):
				for i in range(self.get_stat('num_summons', base=amt_summons[s])):
					tile = random.choice(eligible_tiles)
					eligible_tiles.remove(tile)
					u = summons[s]()
					u.turns_to_death = 10
					self.summon(u, tile)
		
		units = list(self.caster.level.units)
		random.shuffle(units)
		for unit in units:
			if unit == self.caster:
				continue
			unit.apply_buff(BerserkBuff(), self.get_stat('duration'))
			if Tags.Construct in unit.tags:
				unit.deal_damage(unit.cur_hp // 2, Tags.Dark, self)
			if Tags.Demon in unit.tags or Tags.Arcane in unit.tags:
				if not self.get_stat('selective_madness') or not are_hostile(self.caster, unit):
					unit.deal_damage(-unit.max_hp, Tags.Heal, self)
			yield

from .EchoCast import EchoCast

