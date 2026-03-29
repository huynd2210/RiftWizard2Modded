from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class FaeCourt(Spell):

	def on_init(self):
		self.name = "Fae Court"
		self.num_summons = 5
		self.max_charges = 2
		self.heal = 5
		self.minion_range = 4
		self.minion_duration = 15
		self.minion_health = 9
		self.shields = 1

		self.minion_damage = 4

		self.range = 0

		self.level = 5

		self.tags = [Tags.Nature, Tags.Arcane, Tags.Conjuration]

		self.upgrades['winter_fae'] = (1, 5, "Winter Faery", "Summon winter faeries instead of normal ones. Winter faeries resist ice and can cast your Freeze spell on a 5 turn cooldown.")
		self.upgrades['summon_queen'] = (1, 7, "Summon Queen", "A fae queen is summoned as well")
		self.upgrades['glass_fae'] = (1, 9, "Glass Faery", "Summon glass faeries instead of normal ones.")

	def get_description(self):
		return ("Summons a group of [{num_summons}:num_summons] faeries near the caster.\n"
				"The faeries fly, and have [{minion_health}_HP:minion_health], [{shields}_SH:shields], [75_arcane:arcane] resistance, and a passive blink.\n"
			    "The faeries can heal allies for [{heal}_HP:heal], with a range of [{minion_range}_tiles:minion_range].\n"
			    "The faeries have a [{minion_damage}_arcane:arcane] damage attack, with a range of [{minion_range}_tiles:minion_range].\n"
			    "The faeries vanish after [{minion_duration}_turns:minion_duration].").format(**self.fmt_dict())

	def get_extra_examine_tooltips(self):
		return [self.get_faery(), self.spell_upgrades[0], self.get_winter_faery(), self.spell_upgrades[1], self.get_faery_queen(), self.spell_upgrades[2], self.get_glass_faery()]

	def get_faery(self):
		unit = Unit()
		unit.sprite.char = 'f'
		unit.sprite.color = Color(252, 141, 249)

		unit.flying = True
		unit.max_hp = self.get_stat('minion_health')
		unit.shields = self.get_stat('shields')
		unit.buffs.append(TeleportyBuff(chance=.5))
		unit.spells.append(HealAlly(heal=self.get_stat('heal'), range=self.get_stat('minion_range') + 2))

		unit.turns_to_death = self.get_stat('minion_duration')
		unit.team = self.caster.team
		unit.tags = [Tags.Nature, Tags.Arcane, Tags.Living]
		unit.resists[Tags.Arcane] = 50

		unit.name = "Good Faery"
		unit.spells.append(SimpleRangedAttack(damage=self.get_stat('minion_damage'), range=self.get_stat('minion_range'), damage_type=Tags.Arcane))

		return unit

	def get_glass_faery(self):
		unit = self.get_faery()
		glassbolt = SimpleRangedAttack(damage=self.get_stat('minion_damage'), range=self.get_stat('minion_range'), damage_type=Tags.Arcane, effect=Tags.Glassification, buff=GlassPetrifyBuff, buff_duration=1)
		glassbolt.name = "Glassification Bolt"
		unit.spells[1] = glassbolt
		unit.name = "Glass Faery"
		unit.asset_name = "faery_glass"
		unit.tags.append(Tags.Glass)

		return unit

	def get_winter_faery(self):
		unit = self.get_faery()
		unit.name = "Winter Faery"
		unit.asset_name = "faery_ice"
		unit.tags.append(Tags.Ice)

		grant_minion_spell(Freeze, unit, self.caster, cool_down=5)

		unit.resists[Tags.Ice] = 100
		unit.resists[Tags.Fire] = -50

		return unit

	def get_faery_queen(self):
		unit = ThornQueen()
		unit.max_hp += self.minion_health - 9
		for s in unit.spells:
			if hasattr(s, 'damage'):
				s.damage += self.minion_damage - 4
		unit.turns_to_death = self.get_stat('minion_duration')

		return unit

	def cast(self, x, y):
		if self.get_stat('summon_queen'):
			p = self.caster.level.get_summon_point(self.caster.x, self.caster.y, sort_dist=False, flying=True, radius_limit=4)
			if p:	
				unit = self.get_faery_queen()
				self.summon(unit, p)

		for i in range(self.get_stat('num_summons')):

			unit = None
			if self.get_stat('glass_fae'):
				unit = self.get_glass_faery()
			elif self.get_stat('winter_fae'):
				unit = self.get_winter_faery()
			else:
				unit = self.get_faery()

			self.summon(unit, sort_dist=False)
			yield

from .Freeze import Freeze

