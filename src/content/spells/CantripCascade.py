from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class CantripCascade(Spell):

	def on_init(self):
		self.name = "Cantrip Cascade"
		self.level = 5
		self.tags = [Tags.Arcane, Tags.Sorcery]
		self.max_charges = 3
		self.angle = math.pi / 6
		self.range = 7

		self.upgrades['cantrip_burst'] = (1, 3, "Cantrip Burst", "Instead of a cone, Cantrip Cascade casts in a [5_tile:radius] burst.")
		self.upgrades['orb_cantrips'] = (1, 4, "Orb Cascade", "In addition to casting in a cone, all of your orbs cast a random known cantrip on the nearest foe in line of sight.")
		self.upgrades['cast_twos'] = (1, 6, "Evocation Amalgamation", "Additionally cast one random level 2 [sorcery] spell from your spellbook on all targets.") #Do in addition? Or as a replacement?

	def get_impacted_tiles(self, x, y):
		target = Point(x, y)
		burst = None
		if self.get_stat('cantrip_burst'):
			burst = Burst(self.caster.level, Point(x, y), self.get_stat('radius', base=5))
			points = [p for stage in burst for p in stage]
		else: 
			burst = Burst(self.caster.level, self.caster, self.get_stat('range'), expand_diagonals=True, burst_cone_params=BurstConeParams(target, self.angle))
			points = [p for stage in burst for p in stage if (self.caster.level.can_see(self.caster.x, self.caster.y, p.x, p.y))]
		
		if self.get_stat('orb_cantrips'):
			points += [o for o in self.caster.level.units if (not are_hostile(o, self.caster)) and ("Orb" in o.name)] #add Orb tag to Orb summons? Or does this work fine?
		return points

	def cast_instant(self, x, y):
		spells = [s for s in self.caster.spells if s.level == 1 and Tags.Sorcery in s.tags]
		units = [self.caster.level.get_unit_at(p.x, p.y) for p in self.get_impacted_tiles(x, y)]
		enemies = set([u for u in units if u and are_hostile(u, self.caster)])

		pairs = list(itertools.product(enemies, spells))

		random.shuffle(pairs)

		for enemy, spell in pairs:
			self.caster.level.act_cast(self.caster, spell, enemy.x, enemy.y, pay_costs=False)
			
		if self.get_stat('cast_twos'):
			spells = [s for s in self.caster.spells if s.level == 2 if Tags.Sorcery in s.tags]
			for i in range(1): #if we ever want to change the amount, I'll leave the for loop in
				if spells:
					spell = random.choice(spells)
					spells.remove(spell)

					for enemy in enemies:
						if enemy.is_alive():
							self.caster.level.act_cast(self. caster, spell, enemy.x, enemy.y, pay_costs=False)

		if self.get_stat('orb_cantrips'):
			orbs = self.caster.level.units
			orbs = [o for o in orbs if (not are_hostile(o, self.caster)) and ("Orb" in o.name)] #Ditto above comment about Orb tag
			
			for orb in orbs:
				elligible_targets = self.caster.level.get_units_in_los(orb)
				elligible_targets = [u for u in elligible_targets if are_hostile(u, self.caster)]
				
				if elligible_targets:
					target = random.choice(elligible_targets)
					if spells:
						spell = random.choice(spells)
						self.caster.level.act_cast(orb, spell, target.x, target.y, pay_costs=False)

	def get_description(self):
		return ("Cast each of your level 1 sorcery spells on each enemy in a cone.")


