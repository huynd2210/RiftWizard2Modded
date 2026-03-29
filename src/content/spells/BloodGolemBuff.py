from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class BloodGolemBuff(Buff):

	def on_init(self):
		self.name = "Blood Bond"
		self.description = "All damage taken is redirected and redistributed to all [living] allies"
		self.owner_triggers[EventOnPreDamaged] = self.pre_damage

	def pre_damage(self, evt):
		# Do not trigger on cosmetic dmg, resisted damage, or healing
		if evt.unresisted_damage <= 0:
			return

		# Block the damage
		self.owner.shields += 1

		# ..but redeal it to all allies
		allies = [u for u in self.owner.level.units if Tags.Living in u.tags and not are_hostile(self.owner, u)]
		
		divisor = max(1, len(allies))
		to_dist = evt.damage // divisor
		remainder = evt.damage % divisor

		# Makes sure every point is distributed- for instance distributing 3 damage amongst 5 enemies should deal 1 damage to 3 random allies
		remainder_recievers = list(allies)
		random.shuffle(remainder_recievers)
		remainder_recievers = set(remainder_recievers[:remainder])

		for a in allies:
			dmg = to_dist
			if a in remainder_recievers:
				dmg += 1
			if not dmg:
				continue

			a.deal_damage(dmg, evt.damage_type, evt.source)
			for p in self.owner.level.get_points_in_line(a, self.owner)[1:]:
				self.owner.level.show_effect(p.x, p.y, Tags.Dark, minor=True)


