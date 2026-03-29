from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class InvokeSavagerySpell(Spell):

	def on_init(self):
		self.name = "Invoke Savagery"
		self.range = 0
		self.tags = [Tags.Nature, Tags.Sorcery]
		self.level = 2
		self.max_charges = 11
		self.damage = 14
		self.duration = 2

		self.kills = 0
		self.targets = []

		self.upgrades['poison'] = (10, 2, "Venomous Bite", "Poisons targets for 10 turns.")
		self.upgrades['leap_attack'] = (1, 4, "Savage Leap", "Instead of a melee attack, do a leap attack.")
		self.upgrades['recharge_wolf'] = (1, 4, "Scavengers", "Every 3 kills gain a wolf charge.")

	def get_impacted_tiles(self, x, y):
		return [u for u in self.caster.level.units if u != self.caster and not are_hostile(u, self.caster) and Tags.Living in u.tags]

	def cast(self, x, y):
		self.targets = []
		if self.get_stat('leap_attack'):
			attack = LeapAttack(damage=self.get_stat('damage'), range=3, buff=[Stun, Poison][self.get_stat('poison') > 0], buff_duration=[self.get_stat('duration'), self.get_stat('poison')][self.get_stat('poison') > 0])
		else:
			attack = SimpleMeleeAttack(damage=self.get_stat('damage'), buff=[Stun, Poison][self.get_stat('poison') > 0], buff_duration=[self.get_stat('duration'), self.get_stat('poison')][self.get_stat('poison') > 0])

		for unit in self.caster.level.units:
			if unit == self.caster or are_hostile(self.caster, unit):
				continue
			if Tags.Living not in unit.tags:
				continue

			possible_targets = [u for u in self.caster.level.get_units_in_ball(unit, radius=attack.range, diag=True) if are_hostile(u, self.caster)]
			if possible_targets:
				target = random.choice(possible_targets)
				attack.statholder = unit
				attack.caster = unit
				attack.owner = unit
				self.caster.level.act_cast(unit, attack, target.x, target.y, pay_costs=False, instant=True)
				if not target.is_alive() and self.get_stat('recharge_wolf'):
					self.kills += 1
				yield
			
			while self.kills >= 3:
				self.kills -= 3
				wolf_spell = self.caster.get_spell(SummonWolfSpell)
				if wolf_spell:
					wolf_spell.cur_charges = min(wolf_spell.cur_charges + 1, wolf_spell.get_stat('max_charges'))

	def get_description(self):
		return ("Each living ally attacks a random enemy unit in melee range.\n"
				"The attack deals [{damage}_physical:physical] damage and inflicts [{duration}_turns:duration] of [stun].").format(**self.fmt_dict())

from .SummonWolfSpell import SummonWolfSpell

