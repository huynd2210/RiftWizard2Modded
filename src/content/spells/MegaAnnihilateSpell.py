from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns

from .AnnihilateSpell import AnnihilateSpell




class MegaAnnihilateSpell(AnnihilateSpell):

	def on_init(self):
		self.damage = 99
		self.max_charges = 3
		self.name = "Mega Annihilate"
		
		self.tags = [Tags.Chaos, Tags.Sorcery]
		self.level = 5

		self.cascade_range = 0
		self.arcane = 0
		self.dark = 0

		self.upgrades['cascade_range'] =  (4, 3, 'Cascade', 'Hits from Annihilate will jump to nearby targets if the main target is killed')
		self.upgrades['crystal'] =  (1, 2, 'Crystal Annihilation', 'Annihilate deals additional [ice] and [holy] damage hits')
		self.upgrades['max_charges'] = (6, 2, 'Endless Annihilation')

		self.origin_point = None


