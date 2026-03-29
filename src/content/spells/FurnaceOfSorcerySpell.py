from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class FurnaceOfSorcerySpell(Spell):

	def on_init(self):
		self.name = "Furnace of Sorcery"
		self.tags = [Tags.Sorcery, Tags.Metallic, Tags.Conjuration]
		self.level = 6

		self.must_target_empty = True
		self.must_target_walkable = True
		self.max_charges = 1

		example = FurnaceHound()

		self.minion_damage = example.spells[0].damage
		self.minion_range = example.spells[1].range
		self.minion_health = example.max_hp
		self.radius = 4

		self.upgrades['flames'] = (1, 5, "Flames of Sorcery", "The furnace can cast your Flame Burst spell on a 5 turn coodlown.")
		self.upgrades['smithy'] = (1, 4, "Imp Smithy", "The furnace also produces an Copper Imp every 30 damage.")
		self.upgrades['lasers'] = (1, 6, "Arcane Eyebolts", "The hounds can cast your magic missile spell on a 4 turn cooldown.")

	# Do not show radius on targeting
	def get_impacted_tiles(self, x, y):
		if self.get_stat('flames'):
			spell = self.caster.get_or_make_spell(FlameBurstSpell)
			return spell.get_impacted_tiles(x, y)

		return [Point(x, y)]

	def get_extra_examine_tooltips(self):
		return [self.crucible(), FurnaceHound(), self.spell_upgrades[0], self.spell_upgrades[1], CopperImp(), self.spell_upgrades[2]]

	def get_description(self):
		return ("Summons a crucible of pain which summons furnace hounds whenever you deal 100 damage with [sorcery].\n"
				"Furnace hounds have a [{minion_damage}_damage:damage] leap attack with a [{minion_range}_tile:minion_range] range, a [1_fire:fire] damage aura with a [{radius}_tile:radius] radius, and deal [4_fire:fire] damage to enemies that attack them in melee.\n"
				"Furnace hounds are immune to [fire] and [lightning] damage, and take half damage from [physical] and [dark].\n"
				"Furnace hounds take double damage from [holy] and 50% extra damage from [ice].\n").format(**self.fmt_dict())

	def crucible(self):
		crucible = Idol()
		crucible.tags.append(Tags.Metallic)
		crucible.name = "Furnace of Sorcery"
		crucible.asset_name = "crucible_of_pain_idol"
		crucible.buffs.append(FurnaceOfSorceryBuff(self))

		apply_minion_bonuses(self, crucible)

		if self.get_stat('flames'):
			burst = grant_minion_spell(FlameBurstSpell, crucible, self.caster, cool_down=5)
		return crucible

	def cast_instant(self, x, y):
		self.summon(self.crucible(), target=Point(x, y))

from .FlameBurstSpell import FlameBurstSpell
from .FurnaceOfSorceryBuff import FurnaceOfSorceryBuff

