from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class AngelSong(Spell):

	def on_init(self):
		self.name = "Sing"
		self.description = "Living and holy units are healed, undead, demons, and dark units take holy and fire damage."
		self.radius = 5
		self.damage = 2
		self.heal = 1
		self.range = 0
		self.conversion = 0
		self.damage_type = [Tags.Fire, Tags.Holy]

	def cast_instant(self, x, y):
		for unit in self.caster.level.get_units_in_ball(Point(x, y), self.get_stat('radius')):
			if (Tags.Living in unit.tags or Tags.Holy in unit.tags) and unit.cur_hp < unit.max_hp:
				dmg = unit.deal_damage(-self.get_stat('heal'), Tags.Heal, self)
				if self.conversion:
					if not unit.get_buff(ConversionBuff):
						conversion_buff = ConversionBuff()
						conversion_buff.spell = self
						unit.apply_buff(conversion_buff)
					unit.get_buff(ConversionBuff).stacks += abs(dmg)
			if Tags.Dark in unit.tags or Tags.Undead in unit.tags or Tags.Demon in unit.tags:
				unit.deal_damage(self.get_stat('damage'), Tags.Fire, self)
				unit.deal_damage(self.get_stat('damage'), Tags.Holy, self)

	def get_ai_target(self):
		units = self.caster.level.get_units_in_ball(self.caster, self.get_stat('radius'))

		for unit in units:
			if unit.is_player_controlled:
				continue
			if (Tags.Living in unit.tags or Tags.Holy in unit.tags) and unit.cur_hp < unit.max_hp:
				return self.caster
			if Tags.Undead in unit.tags or Tags.Demon in unit.tags or Tags.Dark in unit.tags:
				return self.caster
		return None

from .ConversionBuff import ConversionBuff

