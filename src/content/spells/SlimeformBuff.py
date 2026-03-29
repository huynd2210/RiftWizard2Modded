from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class SlimeformBuff(Buff):

	def __init__(self, spell):
		self.spell = spell
		Buff.__init__(self)

	def on_init(self):
		self.name = "Slime Form"
		self.transform_asset = ["char", "slime_form"]
		self.stack_type = STACK_TYPE_TRANSFORM
		self.resists[Tags.Poison] = 100
		self.resists[Tags.Physical] = 50

	def make_summon(self, base):
		unit = base()
		unit.max_hp = self.spell.get_stat('minion_health')
		unit.spells[0].damage = self.spell.get_stat('minion_damage')
		if not unit.spells[0].melee:
			unit.spells[0].range = self.spell.get_stat('minion_range')
		# Make sure bonuses propogate
		unit.buffs[0].spawner = lambda : self.make_summon(base)
		unit.source = self.spell
		return unit

	def on_advance(self):
		spawn_funcs = [GreenSlime]
		if self.spell.get_stat('fire_slimes'):
			spawn_funcs.append(RedSlime)
		if self.spell.get_stat('ice_slimes'):
			spawn_funcs.append(IceSlime)
		if self.spell.get_stat('void_slimes'):
			spawn_funcs.append(VoidSlime)
		
		spawn_func = random.choice(spawn_funcs)
		unit = self.make_summon(spawn_func)
		self.spell.summon(unit)


