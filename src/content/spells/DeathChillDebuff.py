from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class DeathChillDebuff(Buff):

	def __init__(self, spell):
		self.spell = spell
		Buff.__init__(self)

	def on_init(self):
		self.name = "Death Chill"
		self.color = Tags.Dark.color
		self.buff_type = BUFF_TYPE_CURSE
		self.owner_triggers[EventOnDeath] = self.on_death
		self.asset = ['status', 'deathchill']

	def on_advance(self):
		self.owner.deal_damage(self.spell.get_stat('damage'), Tags.Dark, self.spell)
		if self.spell.get_stat('deal_poison'):
			self.owner.deal_damage(self.spell.get_stat('damage'), Tags.Poison, self.spell)

	def on_death(self, evt):
		self.owner.level.queue_spell(self.burst())

		if self.spell.get_stat('raise_skeleton'):
			skeleton = raise_skeleton(self.spell.caster, self.owner, source=self.spell)
			if skeleton:
				BossSpawns.apply_modifier(BossSpawns.Icy, skeleton)	
				apply_minion_bonuses(self.spell, skeleton)

	def burst(self):
		for unit in self.owner.level.get_units_in_ball(self.owner, self.spell.get_stat('radius')):
			if are_hostile(self.spell.owner, unit):

				for p in self.owner.level.get_points_in_line(self.owner, unit)[1:-1]:
					self.owner.level.show_effect(p.x, p.y, Tags.Ice, minor=True)
				
				damage = unit.deal_damage(self.spell.get_stat('damage'), Tags.Ice, self.spell)
				if damage:
					unit.apply_buff(FrozenBuff(), self.spell.get_stat('duration'))
				yield


