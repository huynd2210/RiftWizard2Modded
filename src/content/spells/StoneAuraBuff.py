from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class StoneAuraBuff(Buff):

	def __init__(self, spell):
		self.spell = spell
		Buff.__init__(self)

	def on_init(self):
		self.name = "Petrification Aura"
		self.description = "Petrify nearby enemies each turn"

		self.global_triggers[EventOnDeath] = self.on_death

	def on_death(self, evt):
		if self.spell.get_stat('wormification') and distance(evt.unit, self.owner) <= self.spell.get_stat('radius') and (evt.unit.get_buff(PetrifyBuff) or evt.unit.get_buff(GlassPetrifyBuff)):
			unit = RockWurm()
			unit.max_hp = evt.unit.max_hp
			self.summon(unit, target=evt.unit)

	def on_advance(self):
		BuffClass = GlassPetrifyBuff if self.spell.get_stat('glassify') else PetrifyBuff
		units = [u for u in self.owner.level.get_units_in_ball(self.owner, self.spell.get_stat('radius'))]
		random.shuffle(units)
		stoned = 0
		for u in units:
			if not are_hostile(self.owner, u):
				continue
			if u.has_buff(BuffClass):
				if self.spell.get_stat('crumbling_aura') and u.cur_hp <= 16:
					u.kill()
				continue
			if stoned < self.spell.get_stat('num_targets'):
				u.apply_buff(BuffClass(), self.spell.get_stat('petrify_duration'))
				stoned += 1

			if stoned >= self.spell.get_stat('num_targets'):
				break


