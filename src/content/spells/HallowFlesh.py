from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class HallowFlesh(Spell):

	def on_init(self):
		self.name = "Plague of Undeath"
		self.tags = [Tags.Dark, Tags.Enchantment]
		self.level = 2
		self.max_charges = 9
		self.range = 8

		self.holy_vulnerability = 100
		self.fire_vulnerability = 0
		self.max_health_loss = 25

		self.damage = 6

		self.upgrades['max_health_loss'] = (25, 2) 
		self.upgrades['fire_vulnerability'] = (50, 2, "Fire Vulnerability")
		self.upgrades['raise_zombie'] = (1, 4, "Plague of Undead", "Raise killed units as zombies.")

	def get_description(self):
		return ("Curse a group of [living] units with the essence of undeath.\n"
				"Affected units become [undead] and lose [living].\n"
				"Affected units lose [{max_health_loss}%:damage] of their max HP.\n"
				"Affected units then take [{damage}_poison:poison] damage.\n"
				"Affected units lose [100_holy:holy] resist.\n"
				"Affected units gain [100_dark:dark] resist.\n"
				"Affected units cannot be healed.").format(**self.fmt_dict())

	def get_impacted_tiles(self, x, y):

		return self.caster.level.get_connected_group_from_point(x, y, required_tags=[Tags.Living], check_hostile=self.caster)

	def cast(self, x, y):
		points = self.get_impacted_tiles(x, y)

		for p in points:
			unit = self.caster.level.get_unit_at(p.x, p.y)
			if unit:
				unit.apply_buff(RotBuff(self))
				unit.deal_damage(self.get_stat('damage'), Tags.Poison, self)
				yield

	def get_ai_target(self):
		targets = [u for u in self.owner.level.units if self.can_cast(u.x, u.y)]
		targets = [u for u in targets if are_hostile(self.caster, u)]
		targets = [u for u in targets if Tags.Living in u.tags]

		if targets:
			return random.choice(targets)

from .RotBuff import RotBuff

