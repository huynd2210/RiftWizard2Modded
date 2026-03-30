from Level import *

from CommonContent import *

import random


class WarlockChaosBarrage(Spell):

	def on_init(self):
		self.name = "Chaos Strike"
		self.description = "Fires bolts at up to 3 enemies in range, each dealing [Fire], [Lightning], or [Physical] damage"

		self.range = 5
		self.damage = 9
		self.damage_type = [Tags.Fire, Tags.Lightning, Tags.Physical]

	def cast(self, x, y):
		targets = [u for u in self.owner.level.get_units_in_ball(self.owner, self.get_stat('range'))]
		targets = [u for u in targets if are_hostile(self.owner, u)]
		targets = [u for u in targets if self.owner.level.can_see(self.owner.x, self.owner.y, u.x, u.y)]
		random.shuffle(targets)
		for t in targets[:3]:
			dtype = random.choice([Tags.Fire, Tags.Lightning, Tags.Physical])
			self.owner.level.show_beam(self.owner, t, dtype, minor=True)
			t.deal_damage(self.get_stat('damage'), dtype, self)
			yield
