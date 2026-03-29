from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns

from .Teleport import Teleport




class BlinkSpell(Teleport):

	def on_init(self):
		self.range = 6
		self.requires_los = True
		self.name = "Blink"
		self.max_charges = 6
		self.tags = [Tags.Arcane, Tags.Sorcery, Tags.Translocation]
		self.level = 3

		self.upgrades['requires_los'] = (-1, 2, "Blindcasting", "Blink can be cast without line of sight")
		self.upgrades['dispersal'] = (1, 2, "Dissolution", "Casting blink also casts disperse")
		self.upgrades['thunder'] = (1, 2, "Thunderblink", "Casting blink casts thunderstrike on the [2:num_targets] closest enemy targets in line of sight.")


