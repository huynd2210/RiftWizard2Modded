from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class IcePhoenixBuff(Buff):
	
	def __init__(self, radius):
		Buff.__init__(self)
		self.radius = radius

	def on_init(self):
		self.color = Tags.Ice.color
		self.owner_triggers[EventOnDeath] = self.on_death
		self.name = "Phoenix Freeze"

	def get_tooltip(self):
		return "On death, create an icy blast which freezes for 4 turns and deals 25 ice damage to enemies and applies 2 shields to allies."

	def on_death(self, evt):
		for p in self.owner.level.get_points_in_ball(self.owner.x, self.owner.y, self.radius):
			unit = self.owner.level.get_unit_at(*p)
			if unit and not are_hostile(unit, self.owner):
				unit.add_shields(2)
			else:
				self.owner.level.deal_damage(p.x, p.y, 25, Tags.Ice, self)
				u = self.owner.level.get_unit_at(p.x, p.y)
				if u:
					u.apply_buff(FrozenBuff(), 4)

from .Freeze import Freeze

