from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class DeathCleaveBuff(Buff):

	def __init__(self, spell):
		self.spell = spell
		Buff.__init__(self)
		self.stack_type = STACK_DURATION
		self.buff_type = BUFF_TYPE_BLESS
		self.asset = ['status', 'death_cleave']
		self.color = Tags.Dark.color

	def on_init(self):
		self.name = "Death Cleave"
		self.description = "Spells will cleave to random valid targets if they kill their main target"
		self.cur_target = None	
		self.owner_triggers[EventOnSpellCast] = self.on_spell_cast	

	def on_spell_cast(self, evt):
		cur_target = evt.caster.level.get_unit_at(evt.x, evt.y)
		if cur_target:
			self.owner.level.queue_spell(self.effect(evt, cur_target))

	def show_fizzle(self, center):
		points = list(self.owner.level.get_adjacent_points(center, filter_walkable=False))
		random.shuffle(points)
		for p in points:
			if p == center:
				continue
			etype = random.choice([Tags.Arcane, Tags.Dark])
			self.owner.level.show_effect(p.x, p.y, etype, minor=True)
			if random.random() < .5:
				yield

	def effect(self, evt, cur_target):
		if not cur_target:
			return

		if not cur_target.is_alive():

			def can_cleave(t):
				if not evt.caster.level.are_hostile(t, evt.caster):
					return False
				if not evt.spell.can_cast(t.x, t.y):
					return False
				return True

			cleave_targets = [u for u in evt.caster.level.units if can_cleave(u)]

			if cleave_targets:
				target = random.choice(cleave_targets)
				yield

				# Draw chain
				for p in self.owner.level.get_points_in_line(cur_target, target)[:-1]:
					self.owner.level.show_effect(p.x, p.y, Tags.Dark, minor=True)

				evt.caster.level.act_cast(evt.caster, evt.spell, target.x, target.y, pay_costs=False)
			# If no cleavable targets exist, show a fizzling out effect on the last target
			else:
				evt.caster.level.queue_spell(self.show_fizzle(evt.caster))

		elif cur_target.is_alive():
			evt.caster.level.queue_spell(self.show_fizzle(cur_target))


