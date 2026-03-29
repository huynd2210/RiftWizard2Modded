from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class RotBuff(Buff):

	def __init__(self, spell):
		self.spell = spell
		Buff.__init__(self)

	def on_init(self):
		self.color = Tags.Dark.color
		self.name = "Hollow Flesh"
		self.asset = ['status', 'rot']
		if self.spell.get_stat('raise_zombie'):
			self.owner_triggers[EventOnDeath] = self.on_death

	def on_death(self, evt):
		zombie = Zombie()
		zombie.max_hp = self.owner.max_hp
		self.spell.summon(zombie, self.owner)

	def on_applied(self, owner):
		self.owner.resists[Tags.Dark] += 100
		self.owner.resists[Tags.Fire] -= self.spell.get_stat('fire_vulnerability')
		self.owner.resists[Tags.Holy] -= 100
		self.owner.resists[Tags.Heal] = 100

		frac = self.spell.get_stat('max_health_loss') / 100

		self.owner.max_hp -= math.floor(self.owner.max_hp * frac)
		self.owner.max_hp = max(self.owner.max_hp, 1)
		if self.owner.cur_hp > self.owner.max_hp:
			self.owner.cur_hp = self.owner.max_hp

		self.owner.tags.append(Tags.Undead) 
		if Tags.Living in self.owner.tags:
			self.owner.tags.remove(Tags.Living)


