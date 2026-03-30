from Level import *

from CommonContent import *

import random


class WizardWheel(Spell):

	def on_init(self):
		self.name = "Wheel of Death"
		self.damage = 27
		self.damage_type = Tags.Dark
		self.range = 0
		self.cool_down = 27
		self.description = "Hits a random target anywhere on the battlefield."

	def cast(self, x, y):
		delay = 15
		for i in range(delay):
			yield

		targets = [u for u in self.caster.level.units if self.caster.level.are_hostile(self.caster, u)]
		if targets:
			target = random.choice(targets)
			target.deal_damage(self.get_stat('damage'), self.damage_type, self)

		for i in range(delay):
			yield
