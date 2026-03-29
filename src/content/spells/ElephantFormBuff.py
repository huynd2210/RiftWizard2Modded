from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class ElephantFormBuff(Buff):

	def __init__(self, spell):
		self.spell = spell
		Buff.__init__(self)

	def on_init(self):
		self.name = "Elephant Form"

		self.resists[Tags.Physical] = 50

		if self.spell.get_stat('fae'):
			self.resists[Tags.Arcane] = 50
		if self.spell.get_stat('burning'):
			self.resists[Tags.Fire] = 50
		if self.spell.get_stat('metallic'):
			self.resists[Tags.Fire] = 25
			self.resists[Tags.Lightning] = 50

		self.transform_asset = ["char", "player_elephant"]
		self.buff_type = BUFF_TYPE_BLESS
		self.stack_type = STACK_TYPE_TRANSFORM
		self.owner_triggers[EventOnSpellCast] = self.on_spell_cast
		self.elephants = []

	def on_spell_cast(self, evt):
		if evt.spell == self.owner.melee_spell:
			return

		if self.spell.get_stat('fae') and Tags.Arcane in evt.spell.tags:
			return
		if self.spell.get_stat('burning') and Tags.Fire in evt.spell.tags:
			return
		if self.spell.get_stat('metallic') and Tags.Metallic in evt.spell.tags:
			return

		self.owner.remove_buff(self)

	def on_applied(self, owner):
		trample = SimpleMeleeAttack(damage=self.spell.get_stat('damage'), trample=True)
		trample.owner = self.owner
		trample.caster = self.owner
		self.owner.melee_spell = trample

	def on_unapplied(self):
		self.owner.melee_spell = None
		for e in self.elephants:
			if e.is_alive():
				e.kill(trigger_death_event=False)
				self.owner.level.show_effect(e.x, e.y, Tags.Translocation)


