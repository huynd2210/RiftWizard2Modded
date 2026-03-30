from Level import *

from CommonContent import *

import random


class PoisonBomberSuicide(Spell):

	def on_init(self):
		self.range = 2
		self.name = "Suicide Explosion"

		self.damage = 15
		self.damage_type = Tags.Poison
		
		self.description = "Suicide atack \n4 tile radius\nAutocast on death"

	def cast(self, x, y):
		self.caster.kill()
		yield
