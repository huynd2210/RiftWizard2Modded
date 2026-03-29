from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class BloodGolemSpell(Spell):

	def on_init(self):
		self.name = "Blood Golem"
		self.minion_damage = 25
		self.tags = [Tags.Metallic, Tags.Blood, Tags.Conjuration]
		self.level = 4
		self.max_charges = 1
		self.hp_cost = 9
		self.color = Tags.Blood.color

		self.upgrades['pain_aura'] = (1, 4, "Pain Aura", "The Blood Golem gains a [5_tile:radius] [poison] and [fire] damage aura.")
		self.upgrades['super_thorns'] = (1, 3, "Greater Thorns", "The Blood Golems thorns damage is increased by its minion damage stat.")
		self.upgrades['vampirism'] = (1, 5, "Vampire Golem", "Whenever the Blood Golem deals damage, half that much healing is distributed amongst its [living] allies.")

	def get_description(self):
		return 	("Summon a Blood Golem.\n"
				 "The golem never takes damage, instead redistributing damage to its master and any [living] allies.\n"
				 "The Golem has a [25_physical:physical] damage melee attack, and thorns which deal 7 [physical] damage to units that attack the golem in melee.")

	def get_extra_examine_tooltips(self):
		return [self.BloodGolem()] + self.spell_upgrades

	def BloodGolem(self):

		unit = Unit()
		unit.tags = [Tags.Construct, Tags.Metallic, Tags.Blood]
		unit.max_hp = 50

		for t in damage_tags:
			unit.resists[t] = 0

		unit.name = 'Blood Golem'
		unit.asset_name = 'golem_blood'

		unit.buffs.append(BloodGolemBuff())
		
		thorns_damage = 7
		if self.get_stat('super_thorns'):
			thorns_damage += self.get_stat('minion_damage')
		
		unit.buffs.append(Thorns(thorns_damage))

		if self.get_stat('pain_aura'):
			radius = 5 + self.get_stat('radius')
			aura = DamageAuraBuff(damage=2, damage_type=[Tags.Poison, Tags.Fire], radius=radius)
			unit.buffs.append(aura)

		unit.spells.append(SimpleMeleeAttack(self.get_stat('minion_damage')))

		if self.get_stat('vampirism'):
			unit.buffs.append(BloodGolemVampirism())

		return unit

	def cast_instant(self, x, y):
		golem = self.BloodGolem()
		apply_minion_bonuses(self, golem)
		self.summon(golem, target=Point(x, y))

from .BloodGolemBuff import BloodGolemBuff
from .BloodGolemVampirism import BloodGolemVampirism

