from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns

from .ElementalEyeBuff import ElementalEyeBuff




class RageEyeBuff(ElementalEyeBuff):

	def __init__(self, freq, berserk_duration, spell):
		ElementalEyeBuff.__init__(self, Tags.Physical, 0, freq, spell)
		self.berserk_duration = berserk_duration
		self.name = "Eye of Rage"
		self.color = Tags.Nature.color
		self.asset = ['status', 'rage_eye']

	def on_shoot(self, target):
		units = [self.owner.level.get_unit_at(target.x, target.y)]
		if self.spell.get_stat('connected_group'):
			units = self.owner.level.get_connected_group_from_point(target.x, target.y, check_hostile=self.owner)
		for unit in units:
			if unit:
				if self.spell.get_stat('lycanthrophy') and Tags.Living in unit.tags and unit.cur_hp <= 25:
					unit.kill()
					newunit = Werewolf()
					apply_minion_bonuses(self.spell, newunit)

					self.spell.summon(newunit, target=unit)
					newunit.apply_buff(BerserkBuff(), 14)
				
				else:
					unit.apply_buff(BerserkBuff(), self.berserk_duration)
					if self.spell.get_stat('fiery_aura'):
						fiery_aura_buff = DamageAuraBuff(2, Tags.Fire, self.spell.get_stat('radius', base=2), friendly_fire=True)
						fiery_aura_buff.name = "Burning Rage"
						unit.apply_buff(fiery_aura_buff, self.berserk_duration)


