from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class WatcherFormSpell(Spell):

	def on_init(self):
		self.name = "Watcher Form"
		self.range = 0
		self.max_charges = 5
		self.duration = 5
		self.element = Tags.Lightning
		self.tags = [Tags.Enchantment, Tags.Lightning, Tags.Arcane]
		self.level = 4

		self.upgrades['pyrostatic_watcher'] = (1, 3, "Pyrostatic Watcher Form", "Instead casts your Pyrostatic Pulse, gain [100_fire:fire] resist instead of 75.")
		self.upgrades['void_watcher'] = (1, 4, "Void Watcher Form", "Instead casts your Void Beam, gain [100_arcane:arcane] resist.  Can fire at targets outside of line of sight.")
		self.upgrades['chain_lightning_watcher'] = (1, 5, "Chain Watcher Form", "Instead casts your Chain Lightning.")

	def cast_instant(self, x, y):
		self.caster.apply_buff(WatcherFormBuff(self), self.get_stat('duration'))
		self.caster.apply_buff(WatcherFormDefenses(self), self.get_stat('duration') + 1)

	def get_description(self):
		return ("Each turn, casts your Lightning Bolt at the farthest enemy in line of sight.\n"
				"You cannot move or cast spells.\n"
				"Gain 100 [physical] resist.\n"
				"Gain 75 [fire] resist.\n"
				"Gain 100 [lightning] resist.\n"
				"Gain 100 [poison] resist.\n"
				"Lasts [{duration}_turns:duration]").format(**self.fmt_dict())

from .WatcherFormBuff import WatcherFormBuff
from .WatcherFormDefenses import WatcherFormDefenses

