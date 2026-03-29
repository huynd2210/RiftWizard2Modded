from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class BloodflameBuff(Buff):

	def on_init(self):
		self.name = "Bloodfire"
		self.color = Tags.Fire.color
		self.buff_type = BUFF_TYPE_BLESS
		self.tag_bonuses[Tags.Fire]['quick_cast'] = 1
		self.owner_triggers[EventOnSpellCast] = self.on_cast
		self.charges = 4

	def on_cast(self, evt):
		self.charges -= 1

		if self.charges == 0:
			self.owner.remove_buff(self)


