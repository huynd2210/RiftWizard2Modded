from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns

from .OrbSpell import OrbSpell




class FrozenOrbSpell(OrbSpell):

	def on_init(self):
		self.name = "Ice Orb"

		self.minion_damage = 6
		self.radius = 4
		self.range = 9
		self.minion_health = 40
		self.level = 4

		self.max_charges = 5

		self.tags = [Tags.Orb, Tags.Conjuration, Tags.Ice]

		self.freeze_chance = 0
		self.dmg_dealt = 0
		self.upgrades['freeze_damage'] = (1, 4, "Frostgleam", "Frozen enemies in radius additionally take [arcane:arcane] damage.")
		self.upgrades['summon_winter_faery'] = (1, 5, "Faebound Orb", "The Orb summons an Ice Faery for every 75 damage it deals.")
		self.upgrades['cast_blizzard'] = (1, 8, "Blizzard Orb", "Ice Orb casts your Blizzard on an 8 turn cooldown.")

	def get_description(self):
		return ("Summon an ice orb next to the caster.\n"
				"Each turn the orb deals [{minion_damage}_ice:ice] damage to enemy units in a [{radius}_tile:radius] radius.\n"
				+ text.frozen_desc +
				"The orb has no will of its own, each turn it will float one tile towards the target.\n"
				"The orb can be destroyed by fire damage.").format(**self.fmt_dict())

	def on_make_orb(self, orb):
		orb.resists[Tags.Fire] = 0
		if self.get_stat('cast_blizzard'):
			grant_minion_spell(BlizzardSpell, orb, self.caster, cool_down=8)

	def make_winter_fae(self):
		winter_fae = FairyIce()
		apply_minion_bonuses(self, winter_fae)
		return winter_fae

	def on_orb_move(self, orb, next_point):
		for p in orb.level.get_points_in_ball(next_point.x, next_point.y, self.get_stat('radius')):
			unit = orb.level.get_unit_at(p.x, p.y)
			if unit and are_hostile(orb, unit):
				dmg = unit.deal_damage(self.get_stat('minion_damage'), Tags.Ice, self)

				if self.get_stat('freeze_damage') and unit.get_buff(FrozenBuff):
					dmg += unit.deal_damage(self.get_stat('minion_damage'), Tags.Arcane, self)

				if self.get_stat('summon_winter_faery'):
					self.dmg_dealt += dmg
					while self.dmg_dealt >= 75:
						self.dmg_dealt -= 75
						winter_fae = self.make_winter_fae()
						self.summon(winter_fae, next_point)

				if random.randint(0, 100) < self.get_stat('freeze_chance'):
					unit.apply_buff(FrozenBuff(), self.get_stat('duration'))
			else:
				if random.random() < .5:
					orb.level.deal_damage(p.x, p.y, 0, Tags.Ice, self)

	def on_orb_collide(self, orb, next_point):
		orb.level.show_effect(next_point.x, next_point.y, Tags.Ice)
		yield

	def get_extra_examine_tooltips(self):
		return [self.spell_upgrades[0], self.spell_upgrades[1], self.make_winter_fae(), self.spell_upgrades[2]]

from .BlizzardSpell import BlizzardSpell

