from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class WovenSorceryBuff(Buff):

	def on_applied(self, owner):
		self.name = "Woven"
		self.color = Tags.Sorcery.color
		self.tag_bonuses[Tags.Sorcery]['damage'] = 3*len([s for s in owner.spells if Tags.Enchantment in s.tags])
		self.tag_bonuses[Tags.Sorcery]['duration'] = len([s for s in owner.spells if Tags.Sorcery in s.tags])
		self.tag_bonuses[Tags.Enchantment]['damage'] = 3*len([s for s in owner.spells if Tags.Enchantment in s.tags])
		self.tag_bonuses[Tags.Enchantment]['duration'] = len([s for s in owner.spells if Tags.Sorcery in s.tags])
		self.buff_type = BUFF_TYPE_BLESS
		self.asset = ['status', 'woven']


