from Level import *

from CommonContent import *

import random


class ReloadSiege(Spell):
	def __init__(self, siege_name):
		self.siege_name = siege_name
		Spell.__init__(self)
		

	def on_init(self):
		self.name = "Resupply %s" % self.siege_name
		self.melee = True
		self.description = "Reduce cooldown of a %s by 1 turn" % self.siege_name
		self.heal = 1
		self.cool_down = 3
		self.range = 1

	def get_ai_target(self):
		potentials = [u for u in self.caster.level.units if not are_hostile(u, self.caster) and u.name == self.siege_name]

		# Filter LOS, range
		potentials = [u for u in potentials if self.can_cast(u.x, u.y)]

		# Filter by ability on cd
		potentials = [u for u in potentials if any(u.cool_downs.get(s, 0) > 0 for s in u.spells)]

		if not potentials:
			return None
		return random.choice(potentials)

	def cast_instant(self, x, y):
		unit = self.caster.level.get_unit_at(x, y)
		if unit:
			for s in unit.cool_downs:
				if unit.cool_downs[s] <= 0:
					continue
				unit.cool_downs[s] -= 1
