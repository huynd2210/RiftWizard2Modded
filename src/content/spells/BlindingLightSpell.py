from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class BlindingLightSpell(Spell):

	def on_init(self):
		self.name = "Blinding Light"

		self.range = 0
		self.max_charges = 4
		self.duration = 4
		self.damage = 5

		self.tags = [Tags.Holy, Tags.Sorcery]
		self.level = 3
		self.dark_units = 0
		self.upgrades['inflict_stun'] = (1, 2, "Halting Light", "Deals [1_turn:duration] of stun to all enemy units.")
		self.upgrades['deal_fire'] = (1, 3, "Searing Light", "Deals [5_fire:fire] damage to all enemy units in LOS.") #restricting it to enemy units for now, maybe the cost could be lowered if it's all units?
		self.upgrades['quick_cast'] = (1, 2, "Quickcast", "Casting Blinding Light only takes half a turn")


	def get_description(self):
		return ("[Blind] all units in line of sight of the caster for [{duration}_turns:duration].\n"
				+ text.blind_desc +
				"Deals [{damage}_holy:holy] damage to affected undead and demon units.").format(**self.fmt_dict())

	def cast(self, x, y):
		targets = [u for u in self.caster.level.get_units_in_los(self.caster) if u != self.caster]
		targets = sorted(targets, key=lambda u: distance(u, self.caster))

		for target in targets:
			target.apply_buff(BlindBuff(), self.get_stat('duration'))

			if self.get_stat('deal_fire') and are_hostile(self.caster, target):
				target.deal_damage(self.get_stat('damage'), Tags.Fire, self)

			if self.get_stat('inflict_stun') and are_hostile(self.caster, target):
				target.apply_buff(Stun(), self.get_stat('duration', base=1))

			if not (Tags.Undead in target.tags or Tags.Demon in target.tags or (self.get_stat('dark_units') and Tags.Dark in target.tags)):
				continue
			target.deal_damage(self.get_stat('damage'), Tags.Holy, self)
			

			yield


