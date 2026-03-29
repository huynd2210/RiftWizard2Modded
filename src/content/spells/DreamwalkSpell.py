from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class DreamwalkSpell(Spell):

	def on_init(self):
		self.name = "Dreamwalk"
		self.tags = [Tags.Arcane, Tags.Enchantment, Tags.Translocation]
		self.level = 2
		self.max_charges = 2
		self.range = 0
		self.duration = 5

	def get_description(self):
		return ("Dreamwalk for 5 turns.  Afterwards, you are returned to the location you cast it at, restored to the HP you cast it at.\n"
			    "Casting Dreamwalk while dreamwalk is already active will simply end the current walk.")

		# 3SP upgrade: Memory walk: refund all SP used during dream walk?
		# 2SP upgrade: resist arcane, dark, holy, and physical damage while dreamwalking ('dreamform')

		#self.upgrades['memory_walk'] = (1, 7, "Memory Walk", "When dreamwalk ends, reset all spell charge counts to what they were at the beginning of the walk.")
		self.upgrades['dream_form'] = (1, 3, "Dream Form", "While dreamwalking, gain 75% resistance to [arcane], [dark], [physical], and [holy] damage.")
		self.upgrades['max_charges'] = (2, 4)

	def cast_instant(self, x, y):
		if self.owner.has_buff(DreamwalkBuff):
			self.owner.remove_buffs(DreamwalkBuff)
		else:
			self.owner.apply_buff(DreamwalkBuff(self), self.get_stat('duration'))

from .DreamwalkBuff import DreamwalkBuff

