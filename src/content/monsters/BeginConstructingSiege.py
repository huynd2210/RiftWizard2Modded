from Level import *

from CommonContent import *

import random


class BeginConstructingSiege(Spell):

	def __init__(self, siegespawn):
		self.siegespawn = siegespawn
		self.siege_name = siegespawn().name
		Spell.__init__(self)
		

	def on_init(self):
		self.range = 5
		self.must_target_empty = True
		self.must_target_walkable = True
		self.cool_down = 30

		self.name = "Construct %s" % self.siegespawn().name
		self.description = "Begins construction of a %s." % self.siegespawn().name

	def cast_instant(self, x, y):
		unit = self.siegespawn()
		unit.cur_hp = unit.max_hp // 4
		
		for s in unit.spells:
			s.siege = True

		self.summon(unit, target=Point(x, y))

	def get_ai_target(self):
		# Do not cast if already adjacent to the target
		adj_points = self.caster.level.get_points_in_ball(self.caster.x, self.caster.y, 2, diag=True)
		for p in adj_points:
			unit = self.caster.level.get_unit_at(p.x, p.y)
			if unit and unit.name == self.siege_name and not are_hostile(self.caster, unit):
				return None

		#place in the openest area within range
		options = [p for p in self.caster.level.get_points_in_ball(self.caster.x, self.caster.y, 2) if self.can_cast(p.x, p.y)]

		# must be able to walk there
		options = [p for p in options if self.caster.level.find_path(self.caster, p, self.caster)]

		if options:
			return random.choice(options)
		else:
			return None

	def can_threaten(self, x, y):
		return False
