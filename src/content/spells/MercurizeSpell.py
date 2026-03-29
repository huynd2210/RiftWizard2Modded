from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class MercurizeSpell(Spell):

	def on_init(self):
		self.name = "Mercurize"

		self.level = 2
		self.tags = [Tags.Dark, Tags.Metallic, Tags.Enchantment, Tags.Conjuration]

		self.damage = 2

		self.max_charges = 6
		self.duration = 6

		self.range = 8

		self.minion_damage = 10

		self.minion_duration = 32

		self.upgrades['dark'] = (1, 4, "Morbidity", "Mercurized targets also take dark damage")
		self.upgrades['corrosion'] = (1, 2, "Corrosion", "Mercurized targets lose 50 physical resist")
		self.upgrades['noxious_aura'] = (1, 4, "Toxic Fumes", "Quicksilver Geists have a noxious aura that deals 1 poison damage to enemy units within [2_tiles:radius] each turn.")
		self.upgrades['vengeance'] = (1, 3, "Mercurial Vengeance", "When a Quicksilver Geist is killed, its killer is affliected with Mercurize.")

	def get_description(self):
		return("Afflict the target with Mercurize.  The target takes [{damage}_poison:poison] and [{damage}_physical:physical] damage each turn for [{duration}_turns:duration].\n"
			   "If the target dies while cursed, it is raised as a Quicksilver Geist.\n"
			   "Geists are flying undead metallic units with many resistances and immunities.\n"
			   "The Geist has max HP equal to the cursed unit, and an attack dealing [{minion_damage}_physical:physical] damage.\n"
			   "Geist disappear after [{minion_duration}_turns:minion_duration]".format(**self.fmt_dict()))

	def can_cast(self, x, y):
		return self.caster.level.get_unit_at(x, y) is not None and Spell.can_cast(self, x, y)

	def cast_instant(self, x, y):
		for p in self.owner.level.get_points_in_line(self.caster, Point(x, y))[1:-1]:
			self.owner.level.show_effect(p.x, p.y, Tags.Dark, minor=True)
		unit = self.caster.level.get_unit_at(x, y)
		if unit:
			unit.apply_buff(MercurizeBuff(self), self.get_stat('duration'))

	def get_geist(self):
		geist = Ghost()
		geist.name = "Mercurial Geist"
		geist.asset_name = "mercurial_geist"
		geist.max_hp = 0
		geist.tags.append(Tags.Metallic)
		trample = SimpleMeleeAttack(damage=self.get_stat('minion_damage'))
		geist.spells = [trample]
		geist.turns_to_death = self.get_stat('minion_duration')
		return geist

	def get_extra_examine_tooltips(self):
		return [self.get_geist()] + self.spell_upgrades

from .MercurizeBuff import MercurizeBuff

