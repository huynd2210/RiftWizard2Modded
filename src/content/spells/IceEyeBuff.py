from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns

from .ElementalEyeBuff import ElementalEyeBuff




class IceEyeBuff(ElementalEyeBuff):

	def __init__(self, damage, freq, spell):
		ElementalEyeBuff.__init__(self, Tags.Ice, damage, freq, spell)
		self.name = "Eye of Ice"
		self.color = Tags.Ice.color
		self.asset = ['status', 'ice_eye']
		self.replacement_spell = Iceball

	def on_shoot(self, target):
		unit = self.owner.level.get_unit_at(target.x, target.y)
		if unit and self.spell.get_stat('freezing'):
			unit.apply_buff(FrozenBuff(), self.spell.get_stat('duration', base=3))

	def on_unapplied(self):
		for i in range(self.spell.get_stat('summon_eyeball')):
			unit = FrostEye()
			unit.spells[0].buff_duration = max([2 + self.spell.duration - 30, 2]) #buffs by diff between 30 and spell's duration, min of 2
			self.spell.summon(unit, self.owner)

from .Iceball import Iceball

