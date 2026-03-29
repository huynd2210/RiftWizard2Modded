from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class SummonWolfSpell(Spell):

	def on_init(self):
		self.max_charges = 7
		self.name = "Wolf"
		self.minion_health = 15
		self.minion_damage = 5

		self.minion_range = 4

		self.upgrades['wolf_pack'] = (2, 4, "Wolf Pack", "Summons a pack of [3:num_summons] wolves instead of just 1.")
		self.upgrades['ice_hound'] = (1, 2, "Ice Hound", "Summon an ice hound instead of a wolf.")
		self.upgrades['clay_hound'] = (1, 3, "Clay Hound", "Summon a clay hound instead of a wolf.")

		self.tags = [Tags.Nature, Tags.Conjuration]
		self.level = 1

		self.must_target_walkable = True
		self.must_target_empty = True

		self.target_empty = True

	def get_extra_examine_tooltips(self):
		return [self.make_wolf(),
				self.spell_upgrades[0],
				self.spell_upgrades[1],
				self.make_ice_wolf(),
				self.spell_upgrades[2],
				self.make_clay_wolf()]

	def make_ice_wolf(self):
		wolf = self.make_wolf()

		ice_spit = SimpleRangedAttack(damage=self.get_stat('minion_damage'), range=self.get_stat('minion_range'), damage_type=Tags.Ice)
		ice_spit.cool_down = 2

		wolf.spells.insert(0, ice_spit)
		wolf.resists[Tags.Ice] = 100
		wolf.resists[Tags.Fire] = -50
		wolf.resists[Tags.Dark] = 50
		wolf.name = "Ice Hound"
		wolf.tags = [Tags.Demon, Tags.Ice]
		wolf.buffs.append(Thorns(4, Tags.Ice))

		return wolf

	def make_clay_wolf(self):
		wolf = self.make_wolf()
		wolf.name = "Clay Hound"
		wolf.asset_name = "earth_hound"

		wolf.resists[Tags.Physical] = 50
		wolf.resists[Tags.Fire] = 50
		wolf.resists[Tags.Lightning] = 50
		wolf.buffs.append(RegenBuff(3))
		return wolf

	def make_wolf(self):
		wolf = Unit()
		wolf.max_hp = self.get_stat('minion_health')
		
		wolf.sprite.char = 'w'
		wolf.sprite.color = Color(102, 77, 51)
		wolf.name = "Wolf"
		wolf.description = "A medium sized beast"
		wolf.spells.append(SimpleMeleeAttack(self.get_stat('minion_damage')))
		wolf.tags = [Tags.Living, Tags.Nature]

		wolf.spells.append(LeapAttack(damage=self.get_stat('minion_damage'), damage_type=Tags.Physical, range=self.get_stat('minion_range')))
		wolf.team = self.caster.team

		return wolf

	def cast(self, x, y):

		num_to_summon = 1
		if self.get_stat('wolf_pack'):
			num_to_summon = self.get_stat('num_summons', base=3)

		for i in range(num_to_summon):
			if self.get_stat('clay_hound'):
				wolf = self.make_clay_wolf()
			elif self.get_stat('ice_hound'):
				wolf = self.make_ice_wolf()
			else:
				wolf = self.make_wolf()
			self.summon(wolf, Point(x, y))
			yield

	def get_description(self):
		return ("Summon a wolf with a leap attack.").format(**self.fmt_dict())


