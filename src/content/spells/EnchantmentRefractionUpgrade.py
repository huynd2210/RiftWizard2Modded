from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class EnchantmentRefractionUpgrade(Upgrade):

	def __init__(self, spell):
		Upgrade.__init__(self)
		self.spell = spell

	def on_init(self):
		self.name = "Enchantment Refraction"
		self.description = "Glass orb recasts any self-targeted enchantment you cast."
		self.owner_triggers[EventOnSpellCast] = self.on_spell_cast
		self.level = 4

	def on_spell_cast(self, evt):
		if self.owner.level.get_unit_at(evt.x, evt.y) == self.owner and Tags.Enchantment in evt.spell.tags:
			for u in self.owner.level.units:
				if self.spell.get_orb(u.x, u.y):
					enchantment_spell = type(evt.spell)()
					enchantment_spell.statholder = self.owner
					enchantment_spell.owner = u
					enchantment_spell.caster = u
					self.owner.level.act_cast(u, enchantment_spell, u.x, u.y, pay_costs=False, instant=True)


