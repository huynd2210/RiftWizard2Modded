from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class ThornyPrisonSpell(Spell):

	def on_init(self):
		self.max_charges = 6
		self.name = "Prison of Thorns"
		self.range = 10
		self.minion_damage = 3
		self.minion_health = 7
		
		self.upgrades['minion_damage'] = (3, 2)
		self.upgrades['minion_health'] = (7, 2)
		self.upgrades['iron'] = (1, 5, "Iron Prison", "Summon iron thorns instead, which deal 3 more damage and are resistant to many forms of damage.", 'prison')
		self.upgrades['icy'] = (1, 6, "Icy Prison", "Summon icy thorns instead, which have a ranged ice attack.", 'prison')
		
		self.minion_duration = 15

		self.tags = [Tags.Nature, Tags.Conjuration]
		self.level = 3

	def get_description(self):
		return ("Surround a group of enemies with carnivorous plants.\n"
				"The plants have [{minion_health}_HP:minion_health] and cannot move.\n"
				"The plants have a melee attack which deals [{minion_damage}_physical:physical] damage.\n"
				"The plants vanish after [{minion_duration}_turns:minion_duration].").format(**self.fmt_dict())

	def get_extra_examine_tooltips(self):
		return [self.thorn(), self.spell_upgrades[0], self.spell_upgrades[1], self.spell_upgrades[2], self.iron_thorn(), self.spell_upgrades[3], self.icy_thorn()]

	def thorn(self):
		unit = Unit()
		unit.name = "Thorny Plant"
		unit.max_hp = self.get_stat('minion_health')
		unit.spells.append(SimpleMeleeAttack(self.get_stat('minion_damage')))
		unit.stationary = True
		unit.turns_to_death = self.get_stat('minion_duration')
		unit.tags = [Tags.Nature]
		return unit

	def iron_thorn(self):
		unit = self.thorn()
		unit.name = "Iron Thorn"
		unit.asset_name = "fae_thorn_iron"
		unit.tags.append(Tags.Metallic)
		unit.spells[0].damage += 3
		return unit

	def icy_thorn(self):
		unit = self.thorn()
		unit.name = "Icy Thorn"
		unit.asset_name = "spriggan_bush_icy"
		unit.spells = [SimpleRangedAttack(damage=self.get_stat('minion_damage'), range=3 + self.get_stat('minion_range'), damage_type=Tags.Ice)]
		return unit

	def cast(self, x, y):
		target_points = self.get_impacted_tiles(x, y)

		random.shuffle(target_points)

		for p in target_points:
			unit = self.thorn()

			if self.get_stat('iron'):
				unit = self.iron_thorn()
			if self.get_stat('icy'):
				unit = self.icy_thorn()
			
			self.summon(unit, p, radius=0)

			yield


	def get_impacted_tiles(self, x, y):

		candidates = set([Point(x, y)])
		unit_group = set()

		while candidates:
			candidate = candidates.pop()
			unit = self.caster.level.get_unit_at(candidate.x, candidate.y)
			if unit and unit not in unit_group and are_hostile(unit, self.caster):
				unit_group.add(unit)

				for q in unit.iter_occupied_points():
					for p in self.caster.level.get_adjacent_points(Point(q.x, q.y), filter_walkable=False):
						if self.caster.level.get_unit_at(p.x, p.y) != unit:
							candidates.add(p)

		outline = set()
		for unit in unit_group:
			for q in unit.iter_occupied_points():
				for p in self.caster.level.get_adjacent_points(Point(q.x, q.y)):
					if not self.caster.level.get_unit_at(p.x, p.y):
						outline.add(p)

		return list(outline)


