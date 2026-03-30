from Level import *

from CommonContent import *

import random


class RepairSiege(Spell):

	def __init__(self, siege_name):
		self.siege_name = siege_name
		Spell.__init__(self)
		

	def on_init(self):
		self.name = "Repair %s" % self.siege_name
		self.melee = True
		self.range = 1
		self.heal = 1
		self.description = "Repair %d damage to a %s" % (self.heal, self.siege_name)
		

	def get_ai_target(self):
		potentials = [u for u in self.caster.level.units if not are_hostile(u, self.caster) and u.name == self.siege_name]

		# Not max hp
		potentials = [u for u in potentials if u.cur_hp < u.max_hp]

		# Filter LOS, range
		potentials = [u for u in potentials if self.can_cast(u.x, u.y)]
		if not potentials:
			return None
		return random.choice(potentials)

	def cast_instant(self, x, y):
		unit = self.caster.level.get_unit_at(x, y)
		if unit:
			unit.deal_damage(-self.heal, Tags.Heal, self)

		
		possible_positions = self.caster.level.get_points_in_ball(self.caster.x, self.caster.y, 1, diag=True)
		opts = [p for p in possible_positions if self.caster.level.can_move(self.caster, p.x, p.y)]
		opts = [p for p in opts if distance(p, unit, diag=True) == 1]

		if not opts:
			return

		# move unit around maybe
		if random.random() < 1 / len(opts):
			return

		p = random.choice(opts)
		self.caster.level.act_move(self.caster, p.x, p.y)
