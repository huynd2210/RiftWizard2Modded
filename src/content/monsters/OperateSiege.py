from Level import *

from CommonContent import *

import random


class OperateSiege(Spell):

	def __init__(self, siege_name):
		self.siege_name = siege_name
		Spell.__init__(self)

	
	def on_init(self):
		self.name = "Operate %s" % self.siege_name
		self.melee = True
		self.range = 1
		self.heal = 2
		self.description = "Activate's a %s" % self.siege_name
		
	def get_ai_target(self):
		potentials = [u for u in self.caster.level.units if not are_hostile(u, self.caster) and u.name == self.siege_name]

		# Not max hp
		potentials = [u for u in potentials if u.cur_hp >= u.max_hp]

		# Filter LOS, range
		potentials = [u for u in potentials if self.can_cast(u.x, u.y)]

		# Filter by fireable
		potentials = [u for u in potentials if any(s for s in u.spells if s.can_pay_costs() and s.get_ai_target())]

		if not potentials:
			return None
		return random.choice(potentials)

	def cast_instant(self, x, y):
		unit = self.caster.level.get_unit_at(x, y)
		spell = unit.spells[0]
		target = spell.get_ai_target()
		if target:
			self.caster.level.act_cast(unit, spell, target.x, target.y)
