from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class EarthquakeSpell(Spell):

	def on_init(self):
		self.name = "Earthquake"

		self.radius = 7
		self.max_charges = 4
		self.range = 0

		self.damage = 21
		self.level = 3
		self.tags = [Tags.Sorcery, Tags.Nature]

		self.upgrades['safety'] = (1, 2, "Safety", "Earthquake will not damage friendly units.")
		self.upgrades['radius_buff'] = (1, 2, "Aftershocks", "Whenever you cast Earthquake, Earthquake gains +2 radius for 2 turns.") #Changed to 2 turns for same reason as Wildfire
		self.upgrades['stun'] = (1, 4, "Magnitude 8.0", "Stuns for 7 turns.") #change to duration for scaling?

	def get_description(self):
		return ("Invoke an earthquake with a [{radius}_tile:radius] radius.\n"
				"Each tile in the area has a 50% chance to be affected.\n"
				"Units on affected tiles take [{damage}_physical:physical] physical damage.\n"
				"Walls on affected tiles are destroyed.").format(**self.fmt_dict())

	def cast(self, x, y):
		points = list(self.caster.level.get_points_in_ball(self.caster.x, self.caster.y, radius=self.get_stat('radius')))
		random.shuffle(points)
		for p in points:

			unit = self.caster.level.get_unit_at(p.x, p.y)
			if unit == self.caster:
				continue

			if self.get_stat('safety') and unit and not are_hostile(self.caster, unit):
				continue

			if random.random() < .5:
				continue

			self.caster.level.show_effect(p.x, p.y, Tags.Physical)

			if random.random() < .3:
				yield

			if unit:
				if self.get_stat('stun'):
					unit.apply_buff(Stun(), 7)
				unit.deal_damage(self.get_stat('damage'), Tags.Physical, self)
				continue

			tile = self.caster.level.tiles[p.x][p.y]
			if not tile.can_walk:
				self.caster.level.make_floor(p.x, p.y)

		if self.get_stat('radius_buff'):
			self.caster.apply_buff(AftershocksBuff(), 2)

from .AftershocksBuff import AftershocksBuff

