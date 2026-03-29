from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class VenomBeast(Spell):

	def on_init(self):
		self.name = "Venom Beast"

		self.level = 4
		self.tags = [Tags.Nature, Tags.Conjuration]
		self.minion_health = 70
		self.minion_damage = 12

		self.max_charges = 3

		self.upgrades['venom_skin'] = (1, 3, "Poison Skin", "The venom beast's skin poison's melee attackers for 5 turns.")
		self.upgrades['resists'] = (50, 2, "Resistances", "The venom beast gains resistance to fire and lightning damage.")
		self.upgrades['minion_health'] = (30, 3)
		self.upgrades['trample'] = (1, 2, "Trample Attack", "The venom beast gains a trample attack on a 2 turn cooldown.")

		self.must_target_walkable = True
		self.must_target_empty = True

	def get_description(self):
		return ("Summon a venom best.\n"
				"The venom beast has [{minion_health}_HP:minion_health], and heals whenever any unit takes poison damage.\n"
				"The venom beast has a melee attack which deals [{minion_damage}_physical:physical] damage and inflicts [5_turns:duration] of [poison].").format(**self.fmt_dict())

	def cast_instant(self, x, y):
		beast = Unit()
		beast.name = "Venom Beast"
		beast.resists[Tags.Poison] = 100
		beast.tags = [Tags.Living, Tags.Poison, Tags.Nature]

		if self.get_stat('trample'):
			trample = SimpleMeleeAttack(damage=self.get_stat('minion_damage'), trample=True)
			trample.cool_down = 2
			trample.name = "Trample"
			beast.spells.append(trample)

		bite = SimpleMeleeAttack(damage=self.get_stat('minion_damage'), buff=Poison, buff_duration=5)
		bite.name = "Poison Bite"
		beast.spells.append(bite)

		beast.buffs = [VenomBeastHealing()]

		if self.get_stat('venom_skin'):
			beast.buffs.append(VenomBeastThorns())

		beast.max_hp = self.get_stat('minion_health')

		beast.resists[Tags.Fire] = self.get_stat('resists')
		beast.resists[Tags.Lightning] = self.get_stat('resists')

		self.summon(beast, target=Point(x, y))

from .VenomBeastHealing import VenomBeastHealing
from .VenomBeastThorns import VenomBeastThorns

