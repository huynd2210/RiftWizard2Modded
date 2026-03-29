from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class SoulWindSpell(Spell):

	def on_init(self):
		self.tags = [Tags.Blood, Tags.Holy, Tags.Dark, Tags.Sorcery]
		self.hp_cost = 54
		self.requires_los = False
		self.range = RANGE_GLOBAL
		self.max_charges = 3
		self.level = 7
		self.damage = 37
		self.name = "Soul Wind"

		# Upgrade 1: All souls ripped
		# Upgrade 2: Mirror
		# Upgrade 3: All units additionally take arcane damage

		self.upgrades['ensoulment'] = (1, 4, "Ensoulment", "Spawn ghosts from non [living] units as well")
		self.upgrades['arcane_wind'] = (1, 5, "Arcane Wind", "Also deals arcane damage to all units in the area of effect")
		self.upgrades['mirror'] = (1, 4, "Dual Wind", "Soul Wind also casts behind the caster.")

	def get_description(self):
		return ("Invokes a soul wind.  All units in the area take [{damage}_dark:dark] damage.\n"
			   "All [undead], [dark], and [demon] units in the area take [{damage}_holy:holy] damage instead.\n"
			   "Summons a spirit from each [Living] unit in the area.\n"
			   "The spirits may have extra abilities and resistances based on the tags of the units they originated from.").format(**self.fmt_dict())

	def get_impacted_tiles(self, x, y):
		line = self.caster.level.get_perpendicular_line(self.caster, Point(x, y))
		result = set()
		for p in line:
			for q in self.caster.level.get_points_in_rect(p.x-1, p.y-1, p.x+1, p.y+1):
				result.add(q)
		if self.get_stat('mirror'):
			mirrored_line = self.caster.level.get_perpendicular_line(self.caster, Point(2*self.caster.x-x, 2*self.caster.y-y))
			for p in mirrored_line:
				for q in self.caster.level.get_points_in_rect(p.x-1, p.y-1, p.x+1, p.y+1):
					result.add(q)
		return result

	def cast(self, x, y):
		for p in self.get_impacted_tiles(x, y):

			unit = self.owner.level.get_unit_at(p.x, p.y)
			if not unit:
				
				if self.get_stat('arcane_wind'):
					dtype = random.choice([Tags.Dark, Tags.Holy, Tags.Arcane])
				else:
					dtype = random.choice([Tags.Dark, Tags.Holy])	
				self.owner.level.show_effect(p.x, p.y, dtype, minor=True)

			if unit:
				dtype = Tags.Dark
				for t in [Tags.Undead, Tags.Demon, Tags.Dark]:
					if t in unit.tags:
						dtype = Tags.Holy
						break

				unit.deal_damage(self.get_stat('damage'), dtype, self)

				if self.get_stat('arcane_wind'):
					unit.deal_damage(self.get_stat('damage'), Tags.Arcane, self)

				if Tags.Living in unit.tags or self.get_stat('ensoulment'):
					ghost = Ghost()
					apply_minion_bonuses(self, ghost)

					opts = [(Tags.Fire, BossSpawns.Flametouched),
							 (Tags.Ice, BossSpawns.Icy),
							 (Tags.Arcane, BossSpawns.Faetouched),
							 (Tags.Lightning, BossSpawns.Stormtouched),
							 (Tags.Chaos, BossSpawns.Chaostouched),
							 (Tags.Metallic, BossSpawns.Metallic)]

					modifier = None
					for t, m in opts:
						if t in unit.tags:
							modifier = m
							break

					if modifier:
						BossSpawns.apply_modifier(m, ghost)

					self.summon(ghost, target=unit)


			if random.random() < .4:
				yield


