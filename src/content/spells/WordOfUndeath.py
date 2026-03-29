from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class WordOfUndeath(Spell):

	def on_init(self):
		self.name = "Word of Undeath"

		self.tags = [Tags.Dark, Tags.Word]
		self.element = Tags.Dark
		self.level = 7
		self.max_charges = 1
		self.range = 0

		self.upgrades['hatred_of_life'] = (1, 3, "Hatred of Life", "All other [living:living] units take [36:poison] poison damage.")
		self.upgrades['spirit_gift'] = (1, 4, "Spirit Gift", "Up to [3:num_targets] allies (excluding [undead]) get the ghostly modifier.")
		self.upgrades['spirit_lich'] = (1, 5, "Spirit of Lichdom", "Up to [3:num_targets] random [living:living] allies get the lich modifier.")

	def get_impacted_tiles(self, x, y):
		return [u for u in self.caster.level.units if u != self.caster]

	def get_description(self):
		return ("All undead units have their current and maximum HP doubled.\n"
				"All other units except the caster lose half their current and maximum HP.").format(**self.fmt_dict())

	def cast(self, x, y):
		if self.get_stat('spirit_gift'):
			eligible_units = [u for u in self.caster.level.units if not are_hostile(self.caster, u) and not Tags.Undead in u.tags and not u.is_player_controlled]
			for i in range(min(self.get_stat('num_targets', base=3), len(eligible_units))):
				eligible_units[i].Anim = None
				BossSpawns.apply_modifier(BossSpawns.Ghostly, eligible_units[i])
		
		if self.get_stat('spirit_lich'):
			eligible_units = [u for u in self.caster.level.units if not are_hostile(self.caster, u) and Tags.Living in u.tags and not Tags.Undead in u.tags and not u.is_player_controlled]
			for i in range(min(self.get_stat('num_targets', base=3), len(eligible_units))):
				eligible_units[i].Anim = None
				BossSpawns.apply_modifier(BossSpawns.Lich, eligible_units[i])
		
		units = list(self.caster.level.units)
		random.shuffle(units)
		for unit in units:
			if unit.is_player_controlled:
				continue
			if Tags.Undead in unit.tags:
				unit.max_hp *= 2
				unit.deal_damage(-unit.cur_hp, Tags.Heal, self)
			else:
				unit.cur_hp //= 2
				unit.cur_hp = max(1, unit.cur_hp)
				unit.max_hp //= 2
				unit.max_hp = max(1, unit.max_hp)
				self.owner.level.show_effect(unit.x, unit.y, Tags.Dark, minor=False)
				if self.get_stat('hatred_of_life') and Tags.Living in unit.tags:
					unit.deal_damage(36, Tags.Poison, self)
				yield


