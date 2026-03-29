from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class SearingSealBuff(Buff):

	def __init__(self, spell, dmg_mod=1):
		self.spell = spell
		self.dmg_mod = dmg_mod
		Buff.__init__(self)

	def on_init(self):
		self.name = "Seal of Searing"
		self.dtypes = [Tags.Fire]
		self.charges = [0]
		if self.spell.get_stat('chaos_seal'):
			self.dtypes = [Tags.Fire, Tags.Lightning, Tags.Physical]
			self.charges = [0, 0, 0]
		self.stack_type = STACK_REPLACE
		self.buff_type = BUFF_TYPE_BLESS
		self.global_triggers[EventOnDamaged] = self.on_damage

	def get_description(self):
		num_charges = 0
		for i in range(len(self.charges)):
			num_charges += self.charges[i]
		return "Gains 1 charge each time an enemy unit takes fire damage.\nOn expiration, deals 1 damage to each enemy in LOS for every 5 charges.\n\nCurrent charges: %d" % num_charges

	def on_damage(self, evt):
		for i in range(len(self.dtypes)):
			if evt.damage_type == self.dtypes[i]:
				self.charges[i] += evt.damage

	def on_unapplied(self):
		self.owner.level.queue_spell(self.sear())

	def sear(self):
		enemies = [u for u in self.owner.level.get_units_in_los(self.owner) if are_hostile(self.owner, u)]
		for i in range(len(self.dtypes)):
			damage = self.charges[i] // 5
			for u in enemies:
				u.deal_damage(damage // self.dmg_mod, self.dtypes[i], self.spell)
				yield
		
		if self.spell.get_stat('slow_burn') and self.dmg_mod != 3:
			self.owner.apply_buff(SearingSealBuff(self.spell, dmg_mod=self.dmg_mod + 1), self.spell.get_stat('duration'))
		if self.spell.get_stat('fire_harvest'):
			while self.charges[0] > 100:
				self.charges[0] -= 100
				self.summon(FireSpirit())


