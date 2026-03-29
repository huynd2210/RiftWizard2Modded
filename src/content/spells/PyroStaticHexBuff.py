from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class PyroStaticHexBuff(Buff):

	def __init__(self, spell):
		self.spell = spell
		Buff.__init__(self)

	def on_init(self):
		self.name = "Pyrostatic Hex"
		self.beam = False
		self.buff_type = BUFF_TYPE_CURSE
		self.color = Tags.Fire.color
		self.owner_triggers[EventOnDamaged] = self.on_damage
		self.asset = ['status', 'pyrostatic_hex']

		if self.spell.get_stat('remove_resistance'):
			self.resists[Tags.Fire] = -25

	def on_damage(self, evt):
		if evt.damage_type != Tags.Fire:
			return

		self.owner.level.queue_spell(self.deal_damage(evt))

	def return_dist(self, unit):
		return distance(self.owner, unit)

	def deal_damage(self, evt):

		redeal_targets = [u for u in self.owner.level.get_units_in_los(self.owner) if are_hostile(u, self.spell.owner) and u != self.owner]
		if not self.beam:
			random.shuffle(redeal_targets)
		else:
			sort(redeal_targets, key=lambda u: distance(u, self.owner))

		for t in redeal_targets[:self.spell.get_stat('num_targets')]:
			if not self.beam:
				for p in self.owner.level.get_points_in_line(self.owner, t)[1:-1]:
					self.owner.level.show_effect(p.x, p.y, Tags.Lightning)
				t.deal_damage(evt.damage, Tags.Lightning, self.spell)
			else:	
				for p in self.owner.level.get_points_in_line(self.owner, t)[1:]:
					self.owner.level.deal_damage(evt.damage // 2, Tags.Lightning, self.spell)
		yield


