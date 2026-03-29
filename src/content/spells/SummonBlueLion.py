from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class SummonBlueLion(Spell):

	def on_init(self):
		self.name = "Blue Lion"
		self.tags = [Tags.Nature, Tags.Holy, Tags.Conjuration, Tags.Arcane]
		self.max_charges = 2
		self.level = 5
		self.minion_health = 28
		self.minion_damage = 7
		self.shield_max = 2
		self.shield_cooldown = 3
		
		self.upgrades['holy_bolt'] = (1, 3, "Holy Bolt", "The Blue Lion's melee attack is replaced by a range 6 holy bolt attack.")
		self.upgrades['healing_light_spell'] = (1, 4, "Shimmermane", "The Blue Lion gains your Healing Light spell on a 7 turn cooldown.")
		self.upgrades['burning_lion'] = (1, 5, "Burning Lion", "Summon a Burning Lion instead of a Blue Lion.")

		self.must_target_empty = True

	def make_lion(self):
		lion = Unit()
		lion.name = "Blue Lion"
		lion.team = self.caster.team
		lion.sprite.char = 'L'
		lion.sprite.color = Color(100, 120, 255)
		lion.asset_name = "blue_lion"
		lion.max_hp = self.get_stat('minion_health')

		lion.flying = True

		sheen_spell = ShieldSightSpell(self.get_stat('shield_cooldown'), self.get_stat('shield_max'))
		sheen_spell.name = "Blue Lion Sheen"

		lion.spells.append(sheen_spell)

		if self.get_stat('holy_bolt'):
			bolt = SimpleRangedAttack(damage=self.get_stat('minion_damage'), damage_type=Tags.Holy, range=6 + self.get_stat('minion_range'))
			bolt.name = "Blue Lion Bolt"
			lion.spells.append(bolt)
		else:
			lion.spells.append(SimpleMeleeAttack(self.get_stat('minion_damage')))

		return lion

	def make_burning_lion(self):
		lion = self.make_lion()
		BossSpawns.apply_modifier(BossSpawns.Flametouched, lion)
		return lion

	def cast_instant(self, x, y):
		
		if self.get_stat('burning_lion'):
			lion = self.make_burning_lion()
		else:
			lion = self.make_lion()

		if self.get_stat('healing_light_spell'):
			grant_minion_spell(HealMinionsSpell, lion, self.caster, cool_down=7)

		lion.tags = [Tags.Nature, Tags.Arcane, Tags.Holy]
		lion.resists[Tags.Arcane] = 50
		lion.resists[Tags.Physical] = 50
		
		self.summon(lion, Point(x, y))
		

	def get_description(self):
		return ("Summon a blue lion.\n"
				"Blue lions have [{minion_health}_HP:minion_health], fly, have [50_arcane:arcane] resist and [50_physical:physical] resist.\n"			
				"Blue lions have a spell that grants [1_SH:shield] to themselves and allies in their line of sight, up to a maximum of [2_SH:shield] with a cooldown of [3_turns:duration].\n"
				"Blue lions also have a melee attack which deals [{minion_damage}_physical:physical] damage.").format(**self.fmt_dict())

	def get_extra_examine_tooltips(self):
		return [self.make_lion(), self.spell_upgrades[0], self.spell_upgrades[1], self.spell_upgrades[2], self.make_burning_lion()]

from .HealMinionsSpell import HealMinionsSpell

