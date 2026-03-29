from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class IceWall(Spell):
	
	def on_init(self):
		self.name = "Wall of Ice"
		self.minion_health = 36
		self.minion_duration = 15
		self.minion_range = 3
		self.minion_damage = 5

		self.level = 4
		self.max_charges = 3

		self.tags = [Tags.Conjuration, Tags.Ice]

		self.range = 7
		self.radius = 3

		self.upgrades['hungry_wall'] = (1, 3, "Hungry Wall", "+1 minion duration whenever an enemy dies of ice damage")
		self.upgrades['fae_wall'] = (1, 5, "Fae Wall", "Ice Walls gain fae modifier.")
		self.upgrades['endless_wall'] = (99, 7, "Endless Wall", "Infinite radius, make floors out of tiles in AoE.")

		# Permafrost
		# Cast your Freeze spell
		# Summon random one offs?
		# infinite radiius????

	def fmt_dict(self):
		d = Spell.fmt_dict(self)
		d['width'] = 1 + 2*d['radius']
		return d

	def get_description(self):
		return ("Summons a line of ice elementals with a length of [{width}_tiles:num_summons].\n"
				"Ice elementals have [{minion_health}_HP:minion_health], [50_physical:physical] resist, [100_ice:ice] resist, [-100_fire:fire] resist, and cannot move.\n"
				"Ice elementals have a ranged attack which deals [{minion_damage}_ice:ice] damage at a range of up to [{minion_range}_tiles:minion_range].\n"
				"The elementals vanish after [{minion_duration}_turns:minion_duration].").format(**self.fmt_dict())

	def make_elemental(self):
		elemental = Unit()
		elemental.name = "Ice Elemental"
		snowball = SimpleRangedAttack(damage=self.get_stat('minion_damage'), damage_type=Tags.Ice, range=self.get_stat('minion_range'))
		snowball.name = "Snowball"
		elemental.spells.append(snowball)
		elemental.max_hp = self.get_stat('minion_health')
		elemental.stationary = True
		elemental.tags = [Tags.Ice]
		elemental.resists[Tags.Physical] = 50
		elemental.resists[Tags.Fire] = -100
		elemental.resists[Tags.Ice] = 100
		elemental.turns_to_death = self.get_stat('minion_duration')

		return elemental

	def make_fae_elemental(self):
		elemental = self.make_elemental()
		BossSpawns.apply_modifier(BossSpawns.Faetouched, elemental)
		return elemental

	def cast(self, x, y):
		for p in self.get_impacted_tiles(x, y):
			
			if self.get_stat('fae_wall'):
				elemental = self.make_fae_elemental()
			else:
				elemental = self.make_elemental()

			if self.get_stat('hungry_wall'):
				elemental.apply_buff(HungryIceWallBuff())

			if self.get_stat('endless_wall') and (self.owner.level.tiles[p.x][p.y].is_wall() or self.owner.level.tiles[p.x][p.y].is_chasm):
				self.owner.level.make_floor(p.x, p.y)

			self.summon(elemental, target=p, radius=0)
			yield

	def get_impacted_tiles(self, x, y): 
		points = self.caster.level.get_perpendicular_line(self.caster, Point(x, y), length=self.get_stat('radius') + self.get_stat('endless_wall'))
		if not self.get_stat('endless_wall'):
			points = [p for p in points if self.caster.level.can_walk(p.x, p.y, check_unit=True)]
		else:
			points = [p for p in points if not self.caster.level.get_unit_at(p.x, p.y)]
		return points

	def get_extra_examine_tooltips(self):
		return [self.make_elemental(), self.spell_upgrades[0], self.spell_upgrades[1], self.make_fae_elemental(), self.spell_upgrades[2]]

from .Freeze import Freeze
from .HungryIceWallBuff import HungryIceWallBuff

