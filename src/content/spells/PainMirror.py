from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class PainMirror(Buff):

	def __init__(self, source=None):
		Buff.__init__(self)
		self.source = source

	def on_init(self):
		self.name = "Pain Mirror"
		self.owner_triggers[EventOnDamaged] = self.on_damage
		self.color = Tags.Dark.color
		self.dmg_tags = [Tags.Dark]
		self.dmg_taken = 0

	def on_damage(self, event):
		if self.source.get_stat('flesh_harvest'):
			self.dmg_taken += event.damage
			while self.dmg_taken >= 100:
				self.dmg_taken -= 100
				flesh_fiend_spell = self.source.caster.get_spell(FleshFiendSpell)
				if flesh_fiend_spell:
					flesh_fiend_spell.cur_charges = min(flesh_fiend_spell.cur_charges + 1, flesh_fiend_spell.get_stat('max_charges'))

		self.owner.level.queue_spell(self.reflect(event.damage))

	def reflect(self, damage):
		for u in self.owner.level.get_units_in_los(self.owner):
			if are_hostile(self.owner, u):
				for tag in self.dmg_tags:
					u.deal_damage(damage, tag, self.source or self)
					yield

from .FleshFiendSpell import FleshFiendSpell

