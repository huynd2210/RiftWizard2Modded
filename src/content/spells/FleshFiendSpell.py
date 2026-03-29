from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class FleshFiendSpell(Spell):

	def on_init(self):
		self.name = "Flesh Fiend"
		self.tags = [Tags.Blood, Tags.Conjuration]
		self.hp_cost = 80
		self.max_charges = 3
		self.level = 5

		self.must_target_walkable = True
		self.must_target_empty = True

		ex = FleshFiend()
		self.minion_health = ex.max_hp
		self.minion_damage = ex.spells[0].damage

		self.upgrades['belly_flop'] = (1, 3, "Belly Flop", "Gains a [25:damage] damage leap attack with a 7 turn cooldown.")
		self.upgrades['char_fiend'] = (1, 5, "Barbeque Fiends", "Summons burning flesh fiends instead of normal ones.")
		self.upgrades['worm_lord'] = (1, 8, "Worm Lord", "Flesh Fiends can cast your Lumbriogenesis spell on a 13 turn cooldown.")


	def get_description(self):
		return ("Summons a Fleshy Mass.\n"
				"Fleshy Masses have [{minion_health}_HP:minion_health] and regenerate 21 HP per turn.\n"
				"Fleshy Masses have a melee attack which deals [{minion_damage}_physical:physical] damage.\n").format(**self.fmt_dict())

	def cast_instant(self, x, y):
		fiend = FleshFiend()

		if self.get_stat('belly_flop'):
			flop = LeapAttack(damage=self.get_stat("minion_damage", base=25), range=self.get_stat('minion_range', base=5))
			flop.cool_down = 7
			fiend.spells.insert(0, flop)

		apply_minion_bonuses(self, fiend)

		if self.get_stat('worm_lord'):
			grant_minion_spell(WormOffering, fiend, self.caster, cool_down=13)

		if self.get_stat('char_fiend'):
			BossSpawns.apply_modifier(BossSpawns.Flametouched, fiend)

		self.summon(fiend, target=Point(x, y))

	def get_extra_examine_tooltips(self):
		return [FleshFiend(), self.spell_upgrades[0], self.spell_upgrades[1], BossSpawns.Flametouched(FleshFiend()), self.spell_upgrades[2]]

from .WormOffering import WormOffering

