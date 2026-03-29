from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class RingOfSpiders(Spell):

	def on_init(self):

		self.name = "Ring of Spiders"
		self.duration = 10
		self.range = 8

		self.level = 5
		self.max_charges = 2

		self.damage = 0
		self.aether_spiders = 0
		self.stun_duration = 1
		
		self.minion_health = 14
		self.minion_damage = 2

		self.upgrades['turbo_toxin'] = (1, 3, "Turbo Toxin", "Units blocking the spider ring instantly take 30 [poison_damage:poison].")
		self.upgrades['stun_duration'] = (4, 3, "Long Webs", "Units blocking the web ring are [stunned] for [5_turns:duration].")
		self.upgrades['aether_spiders'] = (1, 6)

		self.tags = [Tags.Nature, Tags.Conjuration]

	def get_description(self):
		return ("Summons a ring of giant spiders at the target, surrounded by a ring of webs.\n"
			 	"Units blocking the spider ring are [poisoned] for [{duration}_turns:duration], creatures blocking the web ring are [stunned] for [1_turn:duration].\n"
			 	"Giant spiders have [{minion_health}_HP:minion_health] and spin webs.\n"
			 	"Giant spiders have a melee attack which deals [{minion_damage}_physical:physical] and inflicts [5_turns:duration] of [poison].\n"
			 	"Webs [stun] non spider units which step on them for [1_turn:duration].\n"
			 	+ text.poison_desc + text.stun_desc).format(**self.fmt_dict())

	def get_impacted_tiles(self, x, y):
		return self.caster.level.get_points_in_rect(x-2, y-2, x+2, y+2)

	def cast(self, x, y):

		for p in self.get_impacted_tiles(x, y):
			unit = self.caster.level.get_unit_at(p.x, p.y)

			rank = max(abs(p.x - x), abs(p.y - y))

			if rank == 0:
				if self.get_stat('damage'):
					self.caster.level.deal_damage(x, y, self.get_stat('damage'), Tags.Poison, self)
			elif rank == 1:
				if not unit:
					if self.get_stat('aether_spiders'):
						spider = PhaseSpider()
					else:
						spider = GiantSpider()
					spider.team = self.caster.team
					
					spider.spells[0].damage = self.get_stat('minion_damage')
					spider.max_hp = self.get_stat('minion_health')

					self.summon(spider, p)

				if unit:
					if self.get_stat('turbo_toxin'):
						unit.deal_damage(self.get_stat('damage', base=30), Tags.Poison, self)
					unit.apply_buff(Poison(), self.get_stat('duration'))
			else:
				if not unit:
					cloud = SpiderWeb()
					cloud.owner = self.caster
					self.caster.level.add_obj(cloud, *p)
				if unit:
					unit.apply_buff(Stun(), self.get_stat('duration', base=self.get_stat('stun_duration')))
			yield

	def get_extra_examine_tooltips(self):
		return [GiantSpider(), self.spell_upgrades[0], self.spell_upgrades[1], self.spell_upgrades[2], PhaseSpider()]


