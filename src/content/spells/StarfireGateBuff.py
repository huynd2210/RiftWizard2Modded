from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class StarfireGateBuff(Buff): #I separated this into a separate buff so that I wasn't flooding FlameGateBuff with if statements and ternary operators

	def __init__(self, spell):
		Buff.__init__(self)
		self.name = "Starfire Gate"
		self.spell = spell
		self.buff_type = BUFF_TYPE_BLESS
		self.asset = ['status', 'flame_gate']
		self.cast = True
		self.description = "Whenever you cast a fire or arcane spell, temporarily summon a starfire elemental near the target.\n\nThis enchantment ends if you move or cast a spell without the [fire] or [arcane] tags."

	def on_applied(self, owner):
		self.owner_triggers[EventOnSpellCast] = self.on_spell_cast
		self.owner_triggers[EventOnPass] = self.on_pass
		self.color = Color(255, 0, 0)

	def on_advance(self):
		if self.cast == False:
			self.owner.remove_buff(self)
		self.cast = False

	def on_spell_cast(self, spell_cast_event):
		if Tags.Fire in spell_cast_event.spell.tags or Tags.Arcane in spell_cast_event.spell.tags:
			self.owner.level.queue_spell(self.make_elemental(spell_cast_event))
			self.cast = True

	def on_pass(self, evt):
		if self.owner.has_buff(ChannelBuff):
			self.cast = True

	def make_elemental(self, spell_cast_event):
		if Tags.Fire in spell_cast_event.spell.tags or Tags.Arcane in spell_cast_event.spell.tags:
			elemental = Unit()
			elemental.name = 'Starfire Elemental'
			elemental.sprite.char = 'E'
			elemental.sprite.color = Color(255, 0, 0)
			elemental.asset_name = 'starfire_elemental'
			elemental.spells.append(SimpleRangedAttack("Elemental Starfire", self.spell.get_stat('minion_damage'), [Tags.Fire, Tags.Arcane], self.spell.get_stat('minion_range'), radius=self.spell.get_stat('radius')))
			elemental.resists[Tags.Fire] = 100
			elemental.resists[Tags.Arcane] = 100
			elemental.resists[Tags.Physical] = 50
			elemental.resists[Tags.Ice] = -100
			elemental.turns_to_death = self.spell.get_stat('minion_duration')
			elemental.max_hp = self.spell.get_stat('minion_health')
			elemental.team = self.owner.team
			elemental.tags = [Tags.Elemental, Tags.Fire, Tags.Arcane]
			elemental.shields = 1
			self.spell.summon(elemental, target=spell_cast_event)
		yield

from .FlameGateBuff import FlameGateBuff

