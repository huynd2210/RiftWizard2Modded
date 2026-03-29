from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class DarknessBuff(Buff):

	def on_init(self):
		self.name = "Darkness"
		self.color = Tags.Dark.color
		self.description = "Blind all units on the map."
		self.asset = ['status', 'darkness']
		self.darkvision = False
		self.deal_clouds = False
		self.owner_triggers[EventOnUnitAdded] = self.on_unit_added

	def on_unit_added(self, evt):
		self.effect_unit(evt.unit)

	def on_applied(self, evt):
		units = list(self.owner.level.units)
		for unit in units:
			self.effect_unit(unit)

	def on_advance(self):
		units = list(self.owner.level.units)
		for unit in units:
			if not unit.get_buff(BlindBuff):
				self.effect_unit(unit)
			if self.deal_clouds and self.owner.level.tiles[x][y].cloud:
				unit.deal_damage(5, Tags.Dark, self)

	def on_unapplied(self):
		units = list(self.owner.level.units)
		for unit in units:
			buff = unit.get_buff(BlindBuff)
			if buff:
				unit.remove_buff(buff)

	def effect_unit(self, unit):
		if self.darkvision and unit.team == self.owner.team:
			return
		unit.apply_buff(BlindBuff())

from .Darkness import Darkness

