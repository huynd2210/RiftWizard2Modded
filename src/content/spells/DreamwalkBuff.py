from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class DreamwalkBuff(Buff):

	def __init__(self, spell):
		self.spell = spell
		Buff.__init__(self)

	def on_init(self):
		self.name = "Dreamwalking"
		self.buff_type = BUFF_TYPE_BLESS
		self.stack_type = STACK_REPLACE

		if self.spell.get_stat('dream_form'):
			self.resists[Tags.Dark] = 75
			self.resists[Tags.Physical] = 75
			self.resists[Tags.Arcane] = 75
			self.resists[Tags.Holy] = 75

	def on_applied(self, owner):
		self.hp = self.owner.cur_hp
		self.charges = {s: s.cur_charges for s in self.owner.spells}
		self.location = Point(self.owner.x, self.owner.y)

	def on_unapplied(self):

		self.owner.cur_hp = self.hp
		
		if self.spell.get_stat('memory_walk'):
			for s in self.charges:
				if s in self.owner.spells:
					s.cur_charges = self.charges[s]

		if self.location != Point(self.owner.x, self.owner.y):
			tp_point = self.owner.level.get_summon_point(self.location.x, self.location.y, radius_limit=7)
			if tp_point:
				self.owner.level.act_move(self.owner, tp_point.x, tp_point.y, teleport=True)
		else:
			self.owner.level.show_effect(self.owner.x, self.owner.y, Tags.Translocation)


