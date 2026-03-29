from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns

from .ElementalEyeBuff import ElementalEyeBuff




class FireEyeBuff(ElementalEyeBuff):

	def __init__(self, damage, freq, spell):
		ElementalEyeBuff.__init__(self, Tags.Fire, damage, freq, spell)
		self.name = "Eye of Fire"
		self.color = Tags.Fire.color
		self.asset = ['status', 'fire_eye']
		self.replacement_spell = FireballSpell

	def on_unapplied(self):
		for i in range(self.spell.get_stat('summon_eyeball')):
			unit = FlamingEye()
			self.spell.summon(unit, self.owner)

from .FireballSpell import FireballSpell

