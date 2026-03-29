from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class ImmolateBuff(Buff):

	def __init__(self, spell):
		self.spell = spell
		Buff.__init__(self)

	def on_init(self):
		self.name = "Immolated"
		self.buff_type = BUFF_TYPE_CURSE
		self.stack_type = STACK_REPLACE
		self.color = Tags.Fire.color
		self.damage = self.spell.get_stat('damage')
		self.damage_growth = self.spell.get_stat('damage_growth')
		self.asset = ['status', 'burning']

		self.show_effect = False

		if self.spell.get_stat('dragon_soul'):
			self.owner_triggers[EventOnDeath] = self.on_death

	def on_advance(self):
		self.owner.deal_damage(self.damage, Tags.Fire, self.spell)

		if self.spell.get_stat('radiant_heat'):
			for t in self.owner.level.get_tiles_in_ball(self.owner.x, self.owner.y, self.spell.get_stat('radius')):
				u = self.owner.level.get_unit_at(t.x, t.y)

				if not u:
					if random.random() > .7:
						self.owner.level.show_effect(t.x, t.y, Tags.Fire, minor=True)
					continue

				if u == self.owner:
					continue

				if not are_hostile(u, self.spell.caster):
					continue
				
				u.deal_damage(self.damage // 2, Tags.Fire, self.spell)

		self.damage += self.damage_growth

	def on_death(self, evt):
		spells = [s for s in self.spell.caster.spells if Tags.Dragon in s.tags if s.cur_charges < s.get_stat('max_charges') and s.level <= 4]
		if spells:
			spell = random.choice(spells)
			spell.cur_charges += 1


