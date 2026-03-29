from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class LightningHaloBuff(Buff):
	
	def __init__(self, spell):
		Buff.__init__(self)
		self.spell = spell
		self.name = "Lightning Halo"
		self.description = "Deals lightning damage in a ring each turn"
		self.buff_type = BUFF_TYPE_BLESS
		self.asset = ['status', 'lightning_halo']
		self.stack_type = STACK_REPLACE

	def on_init(self):
		self.radius = 1
		self.ring_of_fire = False

	def on_applied(self, owner):
		self.color = Tags.Lightning.color

	def on_advance(self):
		self.owner.level.show_effect(0, 0, Tags.Sound_Effect, 'sorcery_ally')
		points = self.owner.level.get_points_in_ball(self.owner.x, self.owner.y, self.radius)
		points = [p for p in points if p != Point(self.owner.x, self.owner.y) and distance(self.owner, p) >= self.radius - 1]

		for p in points:
			self.owner.level.deal_damage(p.x, p.y, self.spell.get_stat('damage'), self.spell.element, self.spell)
		
		if self.spell.get_stat('radioactivity'):
			targets = self.owner.level.get_units_in_ball(Point(self.owner.x, self.owner.y), self.radius - 1)
			targets = [u for u in targets if are_hostile(u, self.owner)]
			
			for t in targets:
				t.deal_damage(self.spell.get_stat('damage')//2, Tags.Poison, self.spell)
		
		if self.spell.get_stat('ring_of_fire'):
			points_fire = self.owner.level.get_points_in_ball(self.owner.x, self.owner.y, self.radius + 1)
			points_fire = [p for p in points_fire if p != Point(self.owner.x, self.owner.y) and distance(self.owner, p) >= self.radius]
			
			for p in points_fire:
				self.owner.level.deal_damage(p.x, p.y, self.spell.get_stat('damage'), Tags.Fire, self.spell)

		if self.spell.get_stat('expanding'):
			self.radius += 1


