from Level import *

from CommonContent import *

import random


class GeneratorBuff(Buff):

	def __init__(self, spawn_func, spawn_chance):
		Buff.__init__(self)
		self.spawner = spawn_func
		self.spawn_chance = spawn_chance
		self.example_monster = self.spawner()

	def on_advance(self):
		if random.random() < self.spawn_chance:
			unit = self.spawner()

			# Propogate minion bonuses if this summoner was itself summoned from a spell
			unit.source = self.owner.source
			if unit.source:
				apply_minion_bonuses(self.owner.source, unit)

			self.summon(unit)			
			
	def get_tooltip(self):
		return "Has a %d%% chance each turn to spawn a %s" % (int(100 * self.spawn_chance), self.example_monster.name)
