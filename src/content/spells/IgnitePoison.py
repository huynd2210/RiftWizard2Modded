from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class IgnitePoison(Spell):

	def on_init(self):
		self.name = "Combust Poison"
		self.level = 4
		self.tags = [Tags.Sorcery, Tags.Fire, Tags.Nature]		

		self.max_charges = 3

		self.multiplier = 1
		self.radius = 2

		self.stats.append('multiplier')

		self.upgrades['stun'] = (1, 3, "Paralyzing Combustion", "Stuns targets for 3 turns.")
		self.upgrades['healing'] = (1, 3, "Flame Rave", "Heal allies instead of hurting them.")
		self.upgrades['deal_poison'] = (1, 4, "Toxic Embers", "The explosion applies poison to damaged targets for one half of the [fire] damage taken.")

		self.range = 0

	def get_impacted_tiles(self, x, y):
		tiles = set()
		for u in self.owner.level.units:
			if not u.has_buff(Poison):
				continue
			if not are_hostile(u, self.caster):
				continue
			points = [p for stage in Burst(self.caster.level, u, self.get_stat('radius')) for p in stage]
			for p in points:
				tiles.add(p)
		return tiles

	def get_description(self):
		return ("Consume all [poison] on enemy units.\n"
				"Deal [fire] damage in an [{radius}_tile:radius] burst around each affected enemy equal to [{multiplier}x:damage] the amount of poison consumed.").format(**self.fmt_dict())		

	def burst(self, damage, u):
		damage_dealt = 0
		for stage in Burst(self.caster.level, u, self.get_stat('radius')):
			for point in stage:
				unit = self.caster.level.get_unit_at(point.x, point.y)
				if unit:
					if self.get_stat('stun'):
						unit.apply_buff(Stun(), 3)
					if are_hostile(self.caster, unit) or not self.get_stat('healing'):
						damage_dealt = self.caster.level.deal_damage(point.x, point.y, damage, Tags.Fire, self)
					elif self.get_stat('healing'):
						damage_dealt = 0
						self.caster.level.deal_damage(point.x, point.y, -damage, Tags.Heal, self)
					if self.get_stat('deal_poison'):
						if damage_dealt >= 2:
							unit.apply_buff(Poison(), damage_dealt // 2)
				else:
					self.caster.level.deal_damage(point.x, point.y, damage, Tags.Fire, self)

	def cast(self, x, y):

		units = [u for u in self.caster.level.units if are_hostile(u, self.caster) and u.has_buff(Poison)]
		random.shuffle(units)
		
		bursts = []
		
		for u in units:
			# Unit died, or some crazy buff removed poison
			if not u.has_buff(Poison):
				continue

			buff = u.get_buff(Poison)
			damage = buff.turns_left * self.get_stat('multiplier')				
			
			u.remove_buff(buff)
			bursts.append([damage, u])
		
		for b in bursts:
			self.burst(b[0], b[1])
			yield


