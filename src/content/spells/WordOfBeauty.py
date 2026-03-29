from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class WordOfBeauty(Spell):

	def on_init(self):
		self.name = "Word of Beauty"
		self.damage = 25
		self.duration = 7
		self.range = 0
		self.tags = [Tags.Holy, Tags.Lightning, Tags.Word]
		self.level = 7
		self.max_charges = 1

		self.upgrades['beauty_steel'] = (1, 2, "Beauty of Steel", "Also heals allied [metallic:metallic] units.")
		self.upgrades['shield_strip'] = (1, 2, "Shield Strip", "Damaged units lose 1 SH before being damaged.") #assuming this is what you meant?
		self.upgrades['echo'] = (1, 4, "Echoing Beauty", "Auto recast in 10 turns.")

	def get_impacted_tiles(self, x, y):
		return [u for u in self.caster.level.units if u != self.caster]		

	def get_description(self):
		return ("Heal yourself and all living units fully."
				"\nDeal [{damage}_lightning:lightning] damage to [demon] and [undead] units."
				"\n[Stun] all [arcane] units for [{duration}_turns:duration].").format(**self.fmt_dict())

	def cast(self, x, y, is_echo=False):
		if self.get_stat('echo') and not is_echo:
			self.caster.apply_buff(EchoCast(self), 10)
		units = list(self.caster.level.units)
		random.shuffle(units)
		for unit in units:
			if unit.is_player_controlled or Tags.Living in unit.tags or (self.get_stat('beauty_steel') and Tags.Metallic in unit.tags):
				unit.deal_damage(-unit.max_hp, Tags.Heal, self)
			if Tags.Demon in unit.tags or Tags.Undead in unit.tags:
				if self.get_stat('shield_strip'):
					unit.remove_shields(1)
				unit.deal_damage(self.get_stat('damage'), Tags.Lightning, self)
			if Tags.Arcane in unit.tags:
				unit.deal_damage(0, Tags.Physical, self)
				unit.apply_buff(Stun(), self.get_stat('duration'))
			yield

from .EchoCast import EchoCast

