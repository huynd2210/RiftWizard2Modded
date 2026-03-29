from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class MassCalcification(Spell):

	def on_init(self):
		self.name = "Mass Calcification"
		self.tags = [Tags.Dark, Tags.Enchantment]
		self.level = 4
		self.range = 0
		self.max_charges = 3

		self.upgrades['fae_bones'] = (1, 4, "Fae Bones", "Arcane Allies are raised as fae bone shamblers instead of normal ones.")
		self.upgrades['burning_bones'] = (1, 4, "Burning Bones", "Fire allies are raised as burning bone shamblers instead of normal ones.")
		self.upgrades['bone_shards'] = (1, 5, "Bone Shards", "Each slain ally deals [7_physical:physical] damage to up to [3:num_targets] enemies in line of sight.")

	def get_description(self):
		return "All non undead allies are instantly killed and raised as bone shamblers.\nBone Shamblers have the same HP as the raised units, a quarter that much melee damage, and split into smaller shamblers on death."

	def make_shambler(self, u):
		shambler = BoneShambler(u.max_hp)
		if self.get_stat('fae_bones') and Tags.Arcane in u.tags:
			BossSpawns.apply_modifier(BossSpawns.Faetouched, shambler)
		if self.get_stat('burning_bones') and Tags.Fire in u.tags:
			BossSpawns.apply_modifier(BossSpawns.Flametouched, shambler)
		apply_minion_bonuses(self, shambler)
		return shambler

	def cast(self, x, y):
		units = [u for u in self.owner.level.units if u != self.owner and not are_hostile(u, self.owner) and Tags.Undead not in u.tags]
		random.shuffle(units)
		for u in units:
			self.caster.level.show_path_effect(self.caster, u, Tags.Dark, minor=True, inclusive=False)
			yield
			if self.get_stat('bone_shards'):
				targets = [unit for unit in self.caster.level.get_units_in_los(u) if are_hostile(u, unit)]
				if targets:
					random.shuffle(targets)
					for i in range(min(self.get_stat('num_targets', base=3), len(targets))):
						self.caster.level.show_path_effect(u, targets[i], Tags.Physical, minor=True, inclusive=False)
						targets[i].deal_damage(self.get_stat('damage', base=7), Tags.Physical, self)
					yield
			self.caster.level.show_effect(u.x, u.y, Tags.Dark)
			u.kill()
			shambler = self.make_shambler(u)
			self.summon(shambler, target=u)
			yield


