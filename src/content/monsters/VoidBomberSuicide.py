from Level import *

from CommonContent import *

import random


class VoidBomberSuicide(Spell):

	def on_init(self):
		self.range = 1.5
		self.melee = True
		self.name = "Suicide Explosion"

		self.description = "Suicide attack\n3x3 square area\nAutocast on death"

		#For tooltips
		self.damage = 12
		self.damage_type = Tags.Arcane

	def cast(self, x, y):
		self.caster.kill()
		yield
