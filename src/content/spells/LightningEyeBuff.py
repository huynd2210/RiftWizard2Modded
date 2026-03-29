from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns

from .ElementalEyeBuff import ElementalEyeBuff




class LightningEyeBuff(ElementalEyeBuff):

	def __init__(self, damage, freq, spell):
		ElementalEyeBuff.__init__(self, Tags.Lightning, damage, freq, spell)
		self.name = "Eye of Lightning"
		self.color = Tags.Lightning.color
		self.asset = ['status', 'lightning_eye']
		self.replacement_spell = ThunderStrike

	def on_shoot(self, target):
		if self.spell.get_stat('applies_buff'):
			unit = self.owner.level.get_unit_at(target.x, target.y)
			if unit:
				unit.apply_buff(PenetratingGazeBuff())

		path = self.owner.level.get_points_in_line(Point(self.owner.x, self.owner.y), target, find_clear=True)
		for point in path[1:]:
			u = self.owner.level.get_unit_at(point.x, point.y)
			if u and self.spell.get_stat('healing') and not self.owner.level.are_hostile(u, self.owner):
				self.owner.level.deal_damage(point.x, point.y, -self.damage, Tags.Heal, self.spell)
				u.add_shields(1)

from .PenetratingGazeBuff import PenetratingGazeBuff
from .ThunderStrike import ThunderStrike

