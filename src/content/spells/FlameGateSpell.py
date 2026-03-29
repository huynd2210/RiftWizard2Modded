from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class FlameGateSpell(Spell):

	def on_init(self):
		self.range = 0
		self.max_charges = 4
		self.name = "Flame Gate"
		self.minion_duration = 9
		self.tags = [Tags.Fire, Tags.Enchantment, Tags.Conjuration]
		self.level = 3
		self.radius = 0 #This makes it have a radius in get_impacted_tiles but this way it will be affected by trinkets that effect Fire and Enchantment spells

		self.minion_damage = 7
		self.minion_health = 22
		self.minion_range = 4

		self.upgrades['radius'] = (1, 3, "Burst Fire", "Elemental attacks gain 1 radius.")
		self.upgrades['cast_eye'] = (1, 5, "Eye Gate", "Your elementals instantly cast your Eye of Fire spell when summoned")
		self.upgrades['starfire_summon'] = (1, 5, "Starfire Gate", "Starfire Gate can sustain off of both Fire and Arcane spells. Starfire Gate summons Starfire Elementals instead of Fire Elementals.")

	def cast(self, x, y):
		if self.get_stat('starfire_summon'):
			self.caster.apply_buff(StarfireGateBuff(self), 0)
		else:
			self.caster.apply_buff(FlameGateBuff(self), 0)
		yield

	def get_fire_elemental(self):
		elemental = Unit()
		elemental.name = 'Fire Elemental'
		elemental.sprite.char = 'E'
		elemental.sprite.color = Color(255, 0, 0)
		elemental.spells.append(SimpleRangedAttack("Elemental Fire", self.get_stat('minion_damage'), Tags.Fire, self.get_stat('minion_range')))
		elemental.resists[Tags.Fire] = 100
		elemental.resists[Tags.Physical] = 50
		elemental.resists[Tags.Ice] = -100
		elemental.turns_to_death = self.get_stat('minion_duration')
		elemental.max_hp = self.get_stat('minion_health')
		elemental.team = self.owner.team
		elemental.tags = [Tags.Elemental, Tags.Fire]
		return elemental

	def get_starfire_elemental(self):
		elemental = Unit()
		elemental.name = 'Starfire Elemental'
		elemental.sprite.char = 'E'
		elemental.sprite.color = Color(255, 0, 0)
		elemental.asset_name = 'starfire_elemental'
		elemental.spells.append(SimpleRangedAttack("Elemental Starfire", self.get_stat('minion_damage'), [Tags.Fire, Tags.Arcane], self.get_stat('minion_range')))
		elemental.resists[Tags.Fire] = 100
		elemental.resists[Tags.Arcane] = 100
		elemental.resists[Tags.Physical] = 50
		elemental.resists[Tags.Ice] = -100
		elemental.turns_to_death = self.get_stat('minion_duration')
		elemental.max_hp = self.get_stat('minion_health')
		elemental.team = self.owner.team
		elemental.tags = [Tags.Elemental, Tags.Fire, Tags.Arcane]
		elemental.shields = 1
		return elemental

	def get_extra_examine_tooltips(self):
		return [self.get_fire_elemental(), self.spell_upgrades[0], self.spell_upgrades[1], self.spell_upgrades[2], self.get_starfire_elemental()]

	def get_description(self):
		return ("Whenever you cast a [fire] spell, summon a fire elemental at the target of that spell.\n"
				"Fire elementals have [{minion_health}_HP:minion_health], [100_fire:fire] resist, [50_physical:physical] resist, and [-50_ice:ice] resist.\n"
				"Fire elementals have an attack which deals [{minion_damage}_fire:fire] damage with a [{minion_range}_tile:minion_range] range.\n"
				"Fire elementals vanish after [{minion_duration}_turns:minion_duration].\n"
				"This effect ends if you move or cast a spell without the [fire] tag.").format(**self.fmt_dict())

from .FlameGateBuff import FlameGateBuff
from .StarfireGateBuff import StarfireGateBuff

