from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class DragonRoarSpell(Spell):

	def on_init(self):
		self.name = "Dragon Roar"
		self.tags = [Tags.Dragon, Tags.Nature, Tags.Enchantment]
		self.max_charges = 2
		self.level = 6
		self.range = 0

		self.hp_bonus = 25
		self.stats.append('hp_bonus')
		self.damage = 12

		self.duration = 25

		self.upgrades['vitality'] = (1, 2, "Draconic Vitality", "Dragons also gain 6 HP regen for the duration.")
		self.upgrades['vigor'] = (1, 2, "Draconic Vigor", "Dragons gain +2 range to their breath attack")
		self.upgrades['majesty'] = (1, 3, "Draconic Majesty", "On cast, all enemy units adjacent to your dragon minions are stunned for [5_turns:duration].")

		self.cooldown_reduction = 1
		self.stats.append('cooldown_reduction')

	def cast_instant(self, x, y):
		for unit in self.caster.level.units:
			if Tags.Dragon not in unit.tags:
				continue

			if are_hostile(unit, self.caster):
				continue

			unit.apply_buff(DragonRoarBuff(self), self.get_stat('duration'))
			
			if self.get_stat('majesty'):
				for i in range(-1, 2): #-1 thru 1 inclusive
					for j in range(-1, 2):
						u = self.caster.level.get_unit_at(unit.x + i, unit.y + j)
						if u and are_hostile(u, self.caster):
							u.apply_buff(Stun(), self.get_stat('duration', base=5))


	def get_description(self):
		return "All allied dragons gain [{hp_bonus}_max_HP:minion_health], [{damage}:damage] attack damage, and [{cooldown_reduction}_turn:duration] cooldown reduction.\nLasts [{duration}_turns:duration].".format(**self.fmt_dict())

from .DragonRoarBuff import DragonRoarBuff

