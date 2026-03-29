from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class WatcherFormBuff(Stun):

	def __init__(self, spell):
		Stun.__init__(self)
		self.spell = spell

	def on_applied(self, owner):
		self.name = "Watcher Eye"
		self.color = Tags.Enchantment.color

	def on_advance(self):

		possible_targets = self.owner.level.units
		possible_targets = [t for t in possible_targets if self.owner.level.are_hostile(t, self.owner)]

		if not self.spell.get_stat('void_watcher'):
			possible_targets = [t for t in possible_targets if self.owner.level.can_see(t.x, t.y, self.owner.x, self.owner.y)]

		if possible_targets:
			random.shuffle(possible_targets)
			target = max(possible_targets, key=lambda t: distance(t, self.owner))
			self.owner.level.queue_spell(self.shoot(target))
		else:
			# Show the effect fizzling
			self.owner.deal_damage(0, Tags.Lightning, self)

	def shoot(self, target):
		spell_to_cast = self.owner.get_or_make_spell(LightningBoltSpell)
		if self.spell.get_stat('pyrostatic_watcher'):
			spell_to_cast = self.owner.get_or_make_spell(PyrostaticPulse)
		elif self.spell.get_stat('void_watcher'):
			spell_to_cast = self.owner.get_or_make_spell(VoidBeamSpell)
		elif self.spell.get_stat('chain_lightning_watcher'):
			spell_to_cast = self.owner.get_or_make_spell(ChainLightningSpell)

		for _ in self.owner.level.act_cast(self.owner, spell_to_cast, target.x, target.y, pay_costs=False, queue=False):
			yield

from .ChainLightningSpell import ChainLightningSpell
from .LightningBoltSpell import LightningBoltSpell
from .PyrostaticPulse import PyrostaticPulse
from .VoidBeamSpell import VoidBeamSpell

