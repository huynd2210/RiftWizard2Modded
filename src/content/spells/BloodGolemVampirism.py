from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class BloodGolemVampirism(Buff):

	def on_init(self):
		self.name = "Blood Golem Vampirism"
		self.description = "Half of all damage dealt is converted to healing, and then redirected and redistributed to all [living] allies"
		self.global_triggers[EventOnDamaged] = self.on_damage

	def on_damage(self, evt):
		if not evt.source:
			return

		if evt.source.owner != self.owner:
			return

		if evt.damage_type == Tags.Heal:
			return

		# Should redistribute via the other golem buff, and even use the weird remainder math
		self.owner.deal_damage(-evt.damage // 2, Tags.Heal, self)


