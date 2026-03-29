from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class SummonArchon(Spell):

	def on_init(self):

		self.name = "Call Archon"
		self.tags = [Tags.Lightning, Tags.Holy, Tags.Conjuration]

		self.max_charges = 4

		self.minion_health = 77
		self.shields = 3
		self.minion_damage = 14

		self.minion_duration = 17
		self.minion_range = 8

		self.upgrades['healing'] = (1, 3, "Heal Beam", "Archon's attack heals allies it passes through.")
		self.upgrades['cascade'] = (1, 4, "Beam Arc", "Archon's attack arcs a maximum of one time to a nearby enemy.")
		self.upgrades['storm_archon'] = (1, 4, "Storm Archon", "Archon gains 50 Ice resist and its attack also deals Ice damage.")

		self.level = 5

		self.must_target_empty = True

	def get_description(self):
		return ("Summon an Archon.\n"
				"Archons have [{minion_health}_HP:minion_health], [{shields}_SH:shields], and can fly.\n"
				"Archons have beam attacks which deal [{minion_damage}_lightning:lightning] damage to enemies and shield allies.\n"
				"The Archon vanishes after [{minion_duration}_turns:minion_duration].").format(**self.fmt_dict())

	def make_archon(self):

		angel = Unit()
		angel.name = "Archon"
		angel.tags = [Tags.Holy]
		
		angel.sprite.char ='A'
		angel.sprite.color = Tags.Holy.color

		angel.max_hp = self.get_stat('minion_health')
		angel.shields = self.get_stat('shields')

		angel.resists[Tags.Holy] = 100
		angel.resists[Tags.Dark] = 75
		angel.resists[Tags.Lightning] = 75

		lightning = ArchonLightning()
		lightning.damage = self.get_stat('minion_damage')
		lightning.range = self.get_stat('minion_range')
		lightning.healing = self.get_stat('healing')
		lightning.cascade = self.get_stat('cascade')
		lightning.storm_archon = self.get_stat('storm_archon')

		if self.get_stat('storm_archon'):
			lightning.damage_type = [Tags.Ice, Tags.Lightning]

		angel.spells.append(lightning)
		angel.flying = True

		angel.turns_to_death = self.get_stat('minion_duration')
		return angel

	def make_storm_archon(self):
		angel = self.make_archon()
		angel.name = "Storm Archon"
		angel.asset_name = "archon_storm"
		angel.tags.append(Tags.Ice)
		angel.resists[Tags.Ice] = 50
		return angel

	def cast_instant(self, x, y):


		if self.get_stat('storm_archon'):
			angel = self.make_storm_archon()
		else:
			angel = self.make_archon()

		self.summon(angel, Point(x, y))

	def get_extra_examine_tooltips(self):
		return [self.make_archon(), self.spell_upgrades[0], self.spell_upgrades[1], self.spell_upgrades[2], self.make_storm_archon()]

from .ArchonLightning import ArchonLightning

