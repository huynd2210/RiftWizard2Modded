from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class MercurizeBuff(Buff):

	def __init__(self, spell):
		self.spell = spell
		Buff.__init__(self)
		if self.spell.get_stat('corrosion'):
			self.resists[Tags.Physical] = -50

	def on_init(self):
		self.buff_type = BUFF_TYPE_CURSE
		self.name = "Mercurized"
		self.asset = ['status', 'mercurized']
		self.owner_triggers[EventOnDeath] = self.on_death

	def on_advance(self):
		dtypes = [Tags.Physical, Tags.Poison]

		if self.spell.get_stat('dark'):
			dtypes.append(Tags.Dark)

		for dtype in dtypes:
			self.owner.deal_damage(self.spell.get_stat('damage'), dtype, self.spell)
			if not self.owner.is_alive():
				break

	def on_death(self, evt):
		geist = self.spell.get_geist()
		geist.max_hp = self.owner.max_hp

		self.spell.summon(geist, target=self.owner)

		if self.spell.get_stat('noxious_aura'):
			geist.apply_buff(DamageAuraBuff(damage=1, damage_type=Tags.Poison, radius=2))

		if self.spell.get_stat('vengeance'):
			geist.apply_buff(MercurialVengeance(self.spell))

from .MercurialVengeance import MercurialVengeance

