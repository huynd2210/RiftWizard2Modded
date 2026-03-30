from Level import *

from CommonContent import *

import random




class WriteChaosScrolls(Spell):

	def on_init(self):
		self.name = "Scribe Chaos Scrolls"
		self.description = "Summon 2-4 living fireball or lightning scrolls"
		self.range = 0
		self.cool_down = 6

	def cast(self, x, y):

		for i in range(random.randint(2, 4)):
			unit = random.choice([LivingFireballScroll(), LivingLightningScroll()])
			self.summon(unit, sort_dist=False)
			yield


from .LivingFireballScroll import LivingFireballScroll
from .LivingLightningScroll import LivingLightningScroll
