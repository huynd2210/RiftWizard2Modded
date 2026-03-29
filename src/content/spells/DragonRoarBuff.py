from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class DragonRoarBuff(Buff):

	def __init__(self, spell):
		self.spell = spell
		self.vigor = spell.get_stat('vigor')
		Buff.__init__(self)

	def on_init(self):
		self.name = "Dragon Roar"
		self.color = Tags.Dragon.color
		self.stack_type = STACK_INTENSITY
		self.buff_type = BUFF_TYPE_BLESS

	def on_advance(self):
		if self.spell.get_stat('vitality'):
			self.owner.cur_hp = min(self.owner.cur_hp + 6, self.owner.max_hp)

	def on_applied(self, owner):

		owner.cur_hp += self.spell.get_stat('hp_bonus')
		owner.max_hp += self.spell.get_stat('hp_bonus')

		for spell in owner.spells:
			
			if hasattr(spell, 'damage'):
				spell.damage += self.spell.get_stat('damage')

			if isinstance(spell, BreathWeapon):
				spell.cool_down -= 1
				spell.cool_down = max(0, spell.cool_down)
				if self.vigor:
					spell.range += 2

	def on_unapplied(self):

		self.owner.max_hp -= self.spell.get_stat('hp_bonus')
		self.owner.cur_hp = min(self.owner.max_hp, self.owner.cur_hp)

		for spell in self.owner.spells:
			
			if hasattr(spell, 'damage'):
				spell.damage -= self.spell.get_stat('damage')

			if isinstance(spell, BreathWeapon):
				spell.cool_down += 1
				spell.cool_down = max(0, spell.cool_down)
				if self.vigor:
					spell.range -= 2


