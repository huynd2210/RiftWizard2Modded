from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class HeavensWrath(Spell):

	def on_init(self):

		self.name = "Heaven's Wrath"

		self.num_targets = 3

		self.damage = 22

		self.level = 6
		self.max_charges = 2

		self.stun_duration = 0

		self.upgrades['culling'] = (1, 3, "Culling" ,"Heaven's Wrath also damages the units with the lowest current HP.")
		self.upgrades['stun_duration'] = (3, 3, "Halt Heretics", "Heaven's Wrath also applies Stun for [3_turns:duration].")
		self.upgrades['deal_fire'] = (1, 3, "Fiery Wrath", "Heaven's Wrath also deals fire damage.")

		self.tags = [Tags.Holy, Tags.Lightning, Tags.Sorcery]
		self.range = 0

	def get_description(self):
		return ("Deal [{damage}_lightning:lightning] damage and [{damage}_holy:holy] damage to [{num_targets}_units:num_targets] with the highest current HP.\n"
				"Does not target friendly units or gates.").format(**self.fmt_dict())

	def cast(self, x, y):

		orders = [-1]
		if self.get_stat('culling'):
			orders.append(1)

		for order in orders:
			units = [u for u in self.caster.level.units if are_hostile(u, self.caster) and not u.is_lair]
			random.shuffle(units)
			units = sorted(units,  key=lambda u: order * u.cur_hp)
			units = units[:self.get_stat('num_targets')]

			for unit in units:
				unit.deal_damage(self.get_stat('damage'), Tags.Lightning, self)
				for i in range(3):
					yield
				unit.deal_damage(self.get_stat('damage'), Tags.Holy, self)
				for i in range(3):
					yield
				if self.get_stat('deal_fire'):
					unit.deal_damage(self.get_stat('damage'), Tags.Fire, self)
				
				if self.get_stat('stun_duration'):
					stun_duration = self.get_stat('duration', base=self.get_stat('stun_duration')) #reworked to gain bonuses from duration -- yay or nay?
					unit.apply_buff(Stun(), stun_duration)


