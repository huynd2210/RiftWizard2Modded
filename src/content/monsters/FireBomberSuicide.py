from Level import *

from CommonContent import *

import random


class FireBomberSuicide(Spell):

	def on_init(self):
		self.range = 2
		self.name = "Suicide Explosion"

		#For tooltips
		self.damage = 12
		self.damage_type = Tags.Fire

		self.description = "Suicide attack\n2 tile radius\nAutocast on death"

	def cast(self, x, y):
		self.caster.kill()
		yield
