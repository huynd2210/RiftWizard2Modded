from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class ScourgeBuff(Stun):

	def __init__(self, spell):
		self.spell = spell
		Stun.__init__(self)

	def on_init(self):		
		self.buff_type = BUFF_TYPE_CURSE
		self.stack_type	= STACK_NONE
		self.name = "Scourged"
		self.color = Tags.Holy.color
		self.asset = ['status', 'stun']  # TODO- own asset
		self.description = "Cannot move or cast spells.  [Holy] damage dealt to all nearby units each turn."
		
		if self.spell.get_stat('refresh_conjuration') or self.spell.get_stat('refresh_dominate'):
			self.owner_triggers[EventOnDeath] = self.on_death

		self.freeze_animation = True

	def on_advance(self):
		for t in self.owner.level.get_tiles_in_ball(self.owner.x, self.owner.y, self.spell.get_stat('radius')):
			self.owner.level.deal_damage(t.x, t.y, self.spell.get_stat('damage'), Tags.Holy, self.spell)

	def on_death(self, evt):
		spell = None
		if self.spell.get_stat('refresh_conjuration'):
			spells = [s for s in self.spell.owner.spells if Tags.Holy in s.tags and Tags.Conjuration in s.tags]
			if spells:
				spell = random.choice(spells)
		elif self.spell.get_stat('refresh_dominate'):
			spell = self.spell.owner.get_spell(Dominate)

		if spell:
			spell.cur_charges += 1
			spell.cur_charges = min(spell.cur_charges, spell.get_stat('max_charges'))

from .Dominate import Dominate

