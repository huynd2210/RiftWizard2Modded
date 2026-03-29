from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class MysticMemory(Spell):

	def on_init(self):
		self.tags = [Tags.Arcane]
		self.name = "Mystic Memory"
		self.max_charges = 1
		self.level = 6
		self.range = 0
		self.max_channel = 5

		self.upgrades['distant_memory'] = (1, 2, "Distant Memory", "Prioritize regaining charges of depleted spells.")
		self.upgrades['max_channel'] = (5, 3, "Deep Reflection")
		self.upgrades['memory_shield'] = (1, 3, "Shield of Memories", "Gain 2 SH each time you gain charges from this spell.")

	def cast(self, x, y, channel_cast=False):
		if not channel_cast:
			self.caster.apply_buff(ChannelBuff(self.cast, Point(x, y)), self.get_stat('max_channel'))
			return
		
		spells = [s for s in self.caster.spells if s.cur_charges < s.get_stat('max_charges') and s != self]
		if self.get_stat('distant_memory'):
			for s in spells:
				if s != self and s.cur_charges == 0:
					#check if any spells are depleted before prioritizing them
					spells = [s for s in self.caster.spells if s != self and s.cur_charges == 0]
					break
		if spells:
			choice = random.choice(spells)
			choice.cur_charges = min(choice.cur_charges + 1, choice.get_stat('max_charges'))
			if self.get_stat('memory_shield'):
				self.caster.add_shields(2)

		yield

	def can_cast(self, x, y):
		if not [s for s in self.caster.spells if s != self and s.cur_charges < s.get_stat('max_charges')]:
			return False
		return Spell.can_cast(self, x, y)

	def get_description(self):
		return "While channeling, regain a charge of a random other spell. Channels for 5 turns."


