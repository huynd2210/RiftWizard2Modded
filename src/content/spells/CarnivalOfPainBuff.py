from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class CarnivalOfPainBuff(Buff):

	def __init__(self, spell):
		self.spell = spell
		Buff.__init__(self)

	def on_init(self):
		self.name = "Carnival of Pain"
		self.global_triggers[EventOnDamaged] = self.on_damage

		self.kills = 0

		self.buff_type = BUFF_TYPE_BLESS
		self.color = Tags.Chaos.color

	def get_description(self):
		self.description = self.spell.get_description()
		
	def on_damage(self, evt):
		if not are_hostile(self.owner, evt.unit):
			return

		if evt.damage_type not in [Tags.Fire, Tags.Physical, Tags.Lightning]:
			return

		self.owner.level.queue_spell(self.do_damage(evt))

	def do_damage(self, evt):
		modifier = 1
		if self.spell.get_stat('death_power') and not evt.unit.is_alive():
			modifier = 2
		targets = [u for u in self.owner.level.units if are_hostile(u, self.owner) and u != evt.unit]

		random.shuffle(targets)
		targets.sort(key=lambda u: distance(u, evt.unit))

		damage_dealt = 0

		for u in targets[:self.spell.get_stat('num_targets')]:
			self.owner.level.show_beam(evt.unit, u, Tags.Dark)
			damage_dealt += u.deal_damage(evt.damage * modifier, Tags.Dark, self.spell)
			if self.spell.get_stat('summon_tormentor') and not u.is_alive():
				self.kills += 1
				if self.kills >= 3:
					self.kills -= 3
					tormentor_spell = self.owner.get_or_make_spell(SummonFieryTormentor)
					for _ in self.owner.level.act_cast(self.spell.caster, tormentor_spell, u.x, u.y, pay_costs=False, queue=False):
						yield
			yield
		
		if self.spell.get_stat('lifesteal'):
			self.spell.caster.deal_damage(-damage_dealt//2, Tags.Heal, self)

from .SummonFieryTormentor import SummonFieryTormentor

