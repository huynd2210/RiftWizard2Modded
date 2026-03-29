from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class HealMinionsSpell(Spell):

	def on_init(self):
		self.name = "Healing Light"
		self.heal = 25

		self.max_charges = 10
		self.range = 0

		self.upgrades['shields'] = (1, 2, "Shielding Light", "Allies in line of sight gain 1 shield")
		self.upgrades['remove_debuffs'] = (1, 2, "Purifying Light", "Allies in line of sight lose all debuffs")
		self.upgrades['heart_flame'] = (1, 4, "Heartflame", "Whenever Healing Light heals an ally, the nearest enemy in line of sight of that ally takes that much [fire] and [holy] damage.")

		self.tags = [Tags.Holy, Tags.Sorcery]
		self.level = 2

	def get_description(self):
		return "Heal all allies in line of sight for [{heal}_health:heal].".format(**self.fmt_dict())

	def cast(self, x, y):

		for unit in self.caster.level.get_units_in_los(self.caster):
			if not self.caster.level.are_hostile(self.caster, unit) and unit != self.caster:

				# Dont heal the player if a gold drake is casting
				if unit.is_player_controlled:
					continue

				health_dealt = 0
				if unit.cur_hp < unit.max_hp:
					health_dealt -= unit.deal_damage(-self.get_stat('heal'), Tags.Heal, self)
				
				if self.get_stat('shields'):
					unit.add_shields(self.get_stat('shields'))
				
				if self.get_stat('remove_debuffs'):
					for buff in unit.buffs:
						if buff.buff_type == BUFF_TYPE_CURSE:
							unit.remove_buff(buff)
				
				if self.get_stat('heart_flame') and health_dealt > 0:
					possible_targets = self.caster.level.get_units_in_los(unit)
					possible_targets = [t for t in possible_targets if are_hostile(self.caster, t)]
					
					if possible_targets:
						#find nearest target
						target = min(possible_targets, key=lambda t: distance(unit, t))
						
						path = self.caster.level.get_points_in_line(Point(unit.x, unit.y), Point(target.x, target.y), find_clear=True)
						
						for point in path:
							self.owner.level.deal_damage(point.x, point.y, 0, Tags.Fire, self)
							self.owner.level.deal_damage(point.x, point.y, 0, Tags.Holy, self)
						self.owner.level.deal_damage(target.x, target.y, health_dealt, Tags.Fire, self)
						self.owner.level.deal_damage(target.x, target.y, health_dealt, Tags.Holy, self)
				yield


