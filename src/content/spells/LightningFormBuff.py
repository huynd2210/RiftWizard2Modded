from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class LightningFormBuff(Buff):

	def __init__(self, spell, phys_immune = False):
		Buff.__init__(self)
		self.spell = spell
		self.transform_asset = ["char", "player_lightning_form"]
		self.phys_immune = phys_immune
		self.name = "Lightning Form"
		self.buff_type = BUFF_TYPE_BLESS
		self.asset = ['status', 'lightning_form']
		self.color = Tags.Lightning.color
		self.description = "Whenever you cast a lightning spell, if the target square is empty, teleport to the target square.\n\nThis enchantment ends if you fail to cast a [lightning] spell."
		self.cast = True
		self.stack_type = STACK_TYPE_TRANSFORM
		
		self.check_tags = [Tags.Lightning]
		if self.spell.get_stat('fire_form'):
			self.check_tags = [Tags.Lightning, Tags.Fire]
		
		self.linger = 3
		

	def on_advance(self):
		if self.cast == False:
			if not self.spell.get_stat('lingering_form'):
				self.owner.remove_buff(self)
			else:
				self.linger -= 1
			if self.linger <= 0:
				self.owner.remove_buff(self)
		else:
			self.linger = 3
		self.cast = False
		
		if self.spell.get_stat('crackling_aura'):
			targets = self.owner.level.get_units_in_ball(self.owner, self.spell.get_stat('radius', base=5))
			random.shuffle(targets)
			
			for i in range(min(self.spell.get_stat('num_targets', base=4), len(targets))):
				if targets[i] and targets[i].is_alive():
					targets[i].deal_damage(5, Tags.Lightning, self.spell)

	def on_applied(self, caster):
		self.resists[Tags.Lightning] = 100
		self.resists[Tags.Physical] = 100
		if self.spell.get_stat('fire_form'):
			self.resists[Tags.Fire] = 100

		self.owner_triggers[EventOnSpellCast] = self.on_spell_cast
		self.owner_triggers[EventOnPass] = self.on_pass
		self.color = Color(122, 122, 200)

	def on_spell_cast(self, spell_cast_event):
		cast = False
		for tag in self.check_tags:
			if tag in spell_cast_event.spell.tags:
				cast = True
				if self.owner.level.can_move(self.owner, spell_cast_event.x, spell_cast_event.y, teleport=True):
					self.owner.level.queue_spell(self.do_teleport(spell_cast_event.x, spell_cast_event.y))
		self.cast = cast

	def on_pass(self, evt):
		if self.owner.has_buff(ChannelBuff):
			self.cast = True

	def do_teleport(self, x, y):
		if self.owner.level.can_move(self.owner, x, y, teleport=True):
			yield self.owner.level.act_move(self.owner, x, y, teleport=True)


