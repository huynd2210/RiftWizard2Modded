from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class ElementalEyeBuff(Buff):

	def __init__(self, element, damage, freq, spell):
		Buff.__init__(self)
		self.element = element
		self.damage = damage
		self.freq = max(1, freq)
		self.cooldown = freq
		self.color = element.color
		self.buff_type = BUFF_TYPE_BLESS

		freq_str = "each turn" if self.freq == 1 else ("every %d turns" % self.freq)
		self.description = "Deals %d %s damage to a random enemy in LOS %s" % (self.damage, self.element.name, freq_str)
		self.spell = spell

	def on_advance(self):

		self.cooldown -= 1
		if self.cooldown <= 0:
			self.cooldown = self.freq
			possible_targets = self.owner.level.units
			possible_targets = [t for t in possible_targets if self.owner.level.are_hostile(t, self.owner)]
			possible_targets = [t for t in possible_targets if self.owner.level.can_see(t.x, t.y, self.owner.x, self.owner.y)]

			if possible_targets:
				target = random.choice(possible_targets)
				self.owner.level.queue_spell(self.shoot(Point(target.x, target.y)))
				self.cooldown = self.freq

	def shoot(self, target):
		if not self.spell.get_stat('replace_cast'):
			self.owner.level.show_effect(0, 0, Tags.Sound_Effect, 'sorcery_ally')
			path = self.owner.level.get_points_in_line(Point(self.owner.x, self.owner.y), target, find_clear=True)

			for point in path:
				self.owner.level.deal_damage(point.x, point.y, 0, self.element, self.spell)

			unit = self.owner.level.get_unit_at(target.x, target.y)
			self.owner.level.deal_damage(target.x, target.y, self.damage, self.element, self.spell)
			
			if unit and self.spell.get_stat('cascade') and not unit.is_alive():
					possible_targets = self.owner.level.units
					possible_targets = [t for t in possible_targets if self.owner.level.are_hostile(t, self.owner)]
					possible_targets = [t for t in possible_targets if self.owner.level.can_see(t.x, t.y, self.owner.x, self.owner.y)]

					if possible_targets:
						target = random.choice(possible_targets)
						self.owner.level.queue_spell(self.shoot(target))
		else:
			path = self.owner.level.get_points_in_line(Point(self.owner.x, self.owner.y), target, find_clear=True)
			
			for point in path:
				self.owner.level.deal_damage(point.x, point.y, 0, self.element, self.spell)
			
			replacement_spell = self.owner.get_or_make_spell(self.replacement_spell)
			self.owner.level.act_cast(self.owner, replacement_spell, target.x, target.y, pay_costs=False, instant=True)
		
		self.on_shoot(target)
		yield

	def on_shoot(self, target):
		pass


