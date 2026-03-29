from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class BurningHungerBuff(Buff):

	def __init__(self, spell):
		self.spell = spell
		Buff.__init__(self)

	def on_init(self):
		self.description = "Consumes the lowest hp ally each turn, dealing fire damage to nearby enemies"

	def on_advance(self):
		allies = [u for u in self.owner.level.units if not are_hostile(u, self.owner)]

		# WTF
		if not allies:
			return

		# Shuffle to make min random
		random.shuffle(allies)

		ally = min(allies, key=lambda a: a.cur_hp)

		self.owner.level.show_path_effect(self.owner, ally, Tags.Dark, minor=True)
		
		if self.spell.get_stat('archon_beam'):
			for p in self.owner.level.get_points_in_line(self.owner, ally):
				u = self.owner.level.get_unit_at(p.x, p.y)
				if u and not are_hostile(u, self.owner):
					self.owner.level.deal_damage(p.x, p.y, 0, Tags.Lightning, self.spell)
					u.add_shields(1)
				else:
					self.owner.level.deal_damage(p.x, p.y, self.spell.get_stat('damage'), Tags.Lightning, self.spell)

		ally.kill()
		self.owner.level.show_effect(ally.x, ally.y, Tags.Fire)

		for u in self.owner.level.get_units_in_ball(ally, self.spell.get_stat('radius')):
			if self.spell.get_stat('bone_explosion'):
				self.owner.level.show_beam(ally, u, Tags.Physical, minor=True)
				u.deal_damage(self.spell.get_stat('damage'), Tags.Physical, self.spell)
			if not are_hostile(self.owner, u):
				continue
			self.owner.level.show_beam(ally, u, Tags.Fire, minor=True)
			u.deal_damage(self.spell.get_stat('damage'), Tags.Fire, self.spell)


