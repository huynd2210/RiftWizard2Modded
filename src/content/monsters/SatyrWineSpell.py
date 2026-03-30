from Level import *

from CommonContent import *

import random


class SatyrWineSpell(Spell):

	def on_init(self):
		self.name = "Refresh"
		self.description = "Heal self or ally for 5 HP"
		self.range = 1.5
		self.melee = True
		self.can_target_self = True
		self.cool_down = 2

	def get_ai_target(self):
		units = [u for u in self.caster.level.get_units_in_ball(self.caster, 1, diag=True) if not are_hostile(u, self.caster) and u.cur_hp < u.max_hp]
		if units:
			return random.choice(units)
		else:
			return None

	def cast_instant(self, x, y):
		u = self.caster.level.get_unit_at(x, y)
		if u:
			u.deal_damage(-5, Tags.Heal, self)
