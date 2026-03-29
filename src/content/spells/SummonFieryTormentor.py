from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class SummonFieryTormentor(Spell):

	def on_init(self):
		self.name = "Fiery Tormentor"

		self.minion_health = 34
		self.minion_damage = 7
		self.minion_duration = 40
		self.minion_range = 2

		self.radius = 4

		self.max_charges = 7
		self.level = 4

		self.requires_los = False
		self.range = 8

		self.upgrades['frostfire'] = (1, 3, "Frostfire Tormentor", "Summons a frostfire tormentor instead.")
		self.upgrades['metallic'] = (1, 3, "Metallic Tormentor", "Summons a metallic fiery tormentor instead.")
		self.upgrades['mass'] = (1, 6, "Tormenting Mass", "Summons a Fiery Tormenting Mass instead.")

		self.tags = [Tags.Dark, Tags.Fire, Tags.Conjuration]

		self.must_target_walkable = True
		self.must_target_empty = True

	def fmt_dict(self):
		d = Spell.fmt_dict(self)
		d['minion_leech_damage'] = d['minion_damage'] - 5
		return d

	def get_description(self):
		return ("Summon a fiery tormentor.\n"
				"The tormentor has [{minion_health}_HP:minion_health].\n"
				"The tormentor has a burst attack dealing [{minion_damage}_fire:fire] damage with a [{radius}_tile:radius] radius.\n"
				"The tormentor has a lifesteal attack dealing [{minion_leech_damage}_dark:dark] damage with a [{minion_range}_tile:minion_range] range.\n"
				"The tormentor vanishes after [{minion_duration}_turns:minion_duration].").format(**self.fmt_dict())

	def get_impacted_tiles(self, x, y):
		for stage in Burst(self.caster.level, Point(x, y), self.get_stat('radius')):
			for p in stage:
				yield p

	def cast_instant(self, x, y):

		if self.get_stat('frostfire'):
			unit = FrostfireTormentor()
		elif self.get_stat('metallic'):
			unit = BossSpawns.Metallic(FieryTormentor())
		elif self.get_stat('mass'):
			unit = FieryTormentorMass()
		else:
			unit = FieryTormentor()

		apply_minion_bonuses(self, unit)
		unit.max_hp = self.get_stat('minion_health')

		for s in unit.spells:
			if hasattr(s, 'radius') and s.radius > 0:
				s.radius = self.get_stat('radius')

		unit.turns_to_death = self.get_stat('minion_duration')
		
		self.summon(unit, Point(x, y))

	def get_extra_examine_tooltips(self):
		return [FieryTormentor(), self.spell_upgrades[0], FrostfireTormentor(), 
								  self.spell_upgrades[1], BossSpawns.Metallic(FieryTormentor()), 
								  self.spell_upgrades[2], FieryTormentorMass()]


