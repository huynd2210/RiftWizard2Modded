from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class StormNova(Spell):

	def on_init(self):
		self.name = "Storm Burst"
		self.level = 4
		self.tags = [Tags.Ice, Tags.Lightning, Tags.Sorcery]

		self.max_charges = 4

		self.damage = 20
		self.duration = 4
		self.radius = 8
		self.range = 0

		self.upgrades['grants_immunity'] = (100, 2, "Stormshield", "Allies in radius are not affected, and instead gain [ice:ice] and [lightning:lightning] immunity for [4_turns:duration].")
		self.upgrades['dual_burst'] = (1, 4, "Dual Nova", "Enemies take both lightning and ice damage instead of just one, and are both frozen and stunned.")
		self.upgrades['summon_threshold'] = (40, 5, "Spirit Nova", "Summons a Storm Spirit for every 40 damage dealt")

	def get_description(self):
		return ("Unleashes a [{radius}_tile:radius] burst of storm energy.\n"
				"Each tile in the burst takes either [{damage}_ice:ice] damage or [{damage}_lightning:lightning] damage.\n"
				"Units dealt ice damage are [frozen] for [{duration}_turns:duration].\n"
				"Units dealt lightning damage are [stunned] for [{duration}_turns:duration].").format(**self.fmt_dict())

	def cast(self, x, y):
		dmg_dealt = 0
		for stage in Burst(self.caster.level, self.caster, self.get_stat('radius')):
			for p in stage:
				if (p.x, p.y) == (self.caster.x, self.caster.y):
					continue
				dtype = random.choice([Tags.Ice, Tags.Lightning])

				
				unit = self.caster.level.get_unit_at(p.x, p.y)
				if unit:
					if not self.get_stat('grants_immunity') or (self.get_stat('grants_immunity') and are_hostile(self.caster, unit)):

						if dtype == Tags.Ice or self.get_stat('dual_burst'):
							unit.apply_buff(FrozenBuff(), self.get_stat('duration'))
							dmg_dealt += self.caster.level.deal_damage(p.x, p.y, self.get_stat('damage'), Tags.Ice, self)

						if dtype == Tags.Lightning or self.get_stat('dual_burst'):
							unit.apply_buff(Stun(), self.get_stat('duration'))
							dmg_dealt += self.caster.level.deal_damage(p.x, p.y, self.get_stat('damage'), Tags.Lightning, self)

					elif self.get_stat('grants_immunity') and not are_hostile(self.caster, unit):

						buff = Buff()
						buff.resists[Tags.Ice] = self.get_stat('grants_immunity')
						buff.color = Tags.Ice.color
						buff.name = "Ice Immunity"
						unit.apply_buff(buff, self.get_stat('duration'))

						buff = Buff()
						buff.resists[Tags.Lightning] = self.get_stat('grants_immunity')
						buff.color = Tags.Lightning.color
						buff.name = "Lightning Immunity"
						unit.apply_buff(buff, self.get_stat('duration'))
				else:
					self.caster.level.show_effect(p.x, p.y, dtype)

				if self.get_stat('summon_threshold'):
					while dmg_dealt >= self.get_stat('summon_threshold'):
						self.summon(StormSpirit(), self.caster)
						dmg_dealt -= self.get_stat('summon_threshold')
				
				if self.get_stat('clouds'):
					if dtype == Tags.Ice:
						cloud = BlizzardCloud(self.caster)
					if dtype == Tags.Lightning:
						cloud = StormCloud(self.caster)
					self.caster.level.add_obj(cloud, p.x, p.y)

			yield

	def get_impacted_tiles(self, x, y):
		return [p for stage in Burst(self.caster.level, Point(x, y), self.get_stat('radius')) for p in stage]


