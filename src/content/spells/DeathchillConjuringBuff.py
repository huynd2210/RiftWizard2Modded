from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class DeathchillConjuringBuff(Buff):

	def __init__(self, spell):
		Buff.__init__(self)
		self.spell = spell

	def on_init(self):
		self.name = "Deathchill Gate"
		self.buff_type = BUFF_TYPE_BLESS
		self.color = Tags.Dark.color
		self.global_triggers[EventOnDamaged] = self.on_damage

		self.ice = 0
		self.dark = 0
		self.threshold = 50

	def get_description(self):
		return "%d ice damage dealt, %d dark damage dealt" % (self.ice, self.dark)

	def on_damage(self, evt):
		if not are_hostile(evt.unit, self.owner):
			return

		if evt.damage_type == Tags.Ice:
			self.ice += evt.damage

		if evt.damage_type == Tags.Dark:
			self.dark += evt.damage

		while self.ice > 25 and self.dark > 25:
			chimera = DeathchillChimera()

			apply_minion_bonuses(self.spell, chimera)
			self.summon(chimera, radius=4, sort_dist=False)

			self.ice -= 25
			self.dark -= 25


