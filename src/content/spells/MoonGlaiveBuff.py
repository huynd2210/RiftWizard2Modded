from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class MoonGlaiveBuff(Buff):

	def __init__(self, spell, unit):
		self.spell = spell
		self.unit = unit
		Buff.__init__(self)

	def on_init(self):
		self.buff_type = BUFF_TYPE_BLESS
		self.stack_type = STACK_INTENSITY
		self.name = "Moon Glaive"
		self.color = Tags.Arcane.color

	def on_unapplied(self):
		
		if not self.owner.is_alive():
			return

		origin = Point(self.unit.x, self.unit.y)
		self.unit.kill()
		# deal damage along the beam and show proj effect
		for p in self.spell.caster.level.get_points_in_line(origin, self.owner)[:-1]:
			self.spell.caster.level.projectile_effect(p.x, p.y, proj_name='moon_glaive', proj_dest=self.spell.caster, proj_origin=origin)
	
			if self.spell.caster.level.get_unit_at(p.x, p.y):
				self.spell.caster.level.deal_damage(p.x, p.y, self.spell.get_stat('damage'), Tags.Arcane, self)
				self.spell.caster.level.deal_damage(p.x, p.y, self.spell.get_stat('damage'), Tags.Physical, self)
			else:
				self.spell.caster.level.show_effect(p.x, p.y, Tags.Arcane, minor=True)
				
		self.owner.remove_buff(self)


