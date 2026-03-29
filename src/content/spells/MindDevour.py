from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class MindDevour(Spell):

	def on_init(self):
		self.name = "Devour Mind"
		self.range = 5
		self.tags = [Tags.Arcane, Tags.Dark, Tags.Sorcery]
		self.max_charges = 11
		self.level = 2

		self.damage = 24
		self.threshold = .5

		self.requires_los = False

		self.upgrades['huskify'] = (1, 2, "Huskification", "Killed targets are raised as zombies")
		self.upgrades['spiriteater'] = (1, 1, "Spirit Eater", "Can target [demon] and [arcane] units")
		self.upgrades['gluttony'] = (1, 2, "Gluttony", "If Devour Mind kills the target, the charge cost is refunded")

		self.charges_gained = 1


	def get_description(self):
		return ("Deal [{damage}_arcane:arcane] to an enemy unit.\n"
				"Then, if the target is under 50% HP, deal it an additional [{damage}_dark:dark] damage.\n"
				"Can only target [living] units.").format(**self.fmt_dict())

	def can_cast(self, x, y):
		unit = self.caster.level.get_unit_at(x, y)
		if not unit:
			return False

		if not are_hostile(self.caster, unit):
			return False

		if Tags.Living in unit.tags:
			return Spell.can_cast(self, x, y)

		if self.get_stat('spiriteater') and (Tags.Demon in unit.tags or Tags.Arcane in unit.tags):
			return Spell.can_cast(self, x, y)
	
		return False

	def cast(self, x, y):
		unit = self.caster.level.get_unit_at(x, y)
		
		if not unit:
			return

		self.caster.level.deal_damage(x, y, self.get_stat('damage'), Tags.Arcane, self)
		
		if unit.cur_hp / unit.max_hp < .5:
			for i in range(3):
				yield

			self.caster.level.deal_damage(x, y, self.get_stat('damage'), Tags.Dark, self)

		if self.get_stat('gluttony') and not unit.is_alive():
			self.cur_charges += 1
			self.cur_charges = min(self.cur_charges, self.get_stat('max_charges'))
		if self.get_stat('huskify') and not unit.is_alive():
			zombie = Zombie()
			apply_minion_bonuses(self, zombie)
			zombie.max_hp = unit.max_hp
			self.summon(zombie, target=unit)


