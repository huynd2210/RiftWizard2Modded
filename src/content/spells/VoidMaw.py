from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class VoidMaw(Spell):

	def on_init(self):
		self.name = "Hungry Maw"

		self.max_charges = 6
		self.level = 2
		self.tags = [Tags.Arcane, Tags.Conjuration]
		self.range = 7

		self.minion_range = 7
		self.minion_damage = 9
		self.minion_health = 8
		self.minion_duration = 15
		self.shields = 2

		self.upgrades['devour'] = (1, 3, "Gnashing Teeth", "Hungry Maw gains a [physical] melee attack which attacks four times")
		self.upgrades['shields'] = (5, 3, "Invincible Maw")
		self.upgrades['void'] = (1, 5, "Void Maw", "Hungry Maw gains a wall melting arcane beam attack")
		
		self.must_target_empty = True

	def get_description(self):
		return ("Summons a hungry maw.\n"
				"The maw is shielded, floats, and is stationary.\n"
				"The maw has a ranged [physical] attack, which pulls enemies towards it.\n"
				"The maw vanishes after [{minion_duration}_turns:minion_duration].").format(**self.fmt_dict())
	
	def get_extra_examine_tooltips(self):
		return [self.make_maw()] + self.spell_upgrades

	def make_maw(self):
		u = Unit()
		u.tags = [Tags.Arcane, Tags.Demon]
		u.name = "Hungry Maw"
		u.max_hp = self.get_stat('minion_health')
		u.shields = self.get_stat('shields')
		u.asset_name = 'floating_mouth'


		if self.get_stat('devour'):
			devour = SimpleMeleeAttack(damage=self.get_stat('minion_damage'), attacks=4)
			devour.name = "Gnashing Teeth"
			u.spells.append(devour)

		u.spells.append(PullAttack(damage=self.get_stat('minion_damage'), range=self.get_stat('minion_range'), color=Tags.Tongue.color))

		if self.get_stat('void'):
			beam = SimpleRangedAttack(damage=self.get_stat('minion_damage'), range=self.get_stat('minion_range')+3, melt=True,
			 						  damage_type=Tags.Arcane, beam=True)
			beam.cool_down = 3
			u.spells.insert(0, beam)

		u.flying = True
		u.stationary = True

		u.turns_to_death = self.get_stat('minion_duration')

		u.resists[Tags.Arcane] = 75
		u.resists[Tags.Dark] = 50
		u.resists[Tags.Lightning] = -50
		return u

	def cast_instant(self, x, y):
		u = self.make_maw()
		self.summon(u, Point(x, y))


