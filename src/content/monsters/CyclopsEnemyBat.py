from Level import *

from CommonContent import *

import random


class CyclopsEnemyBat(Spell):

	def on_init(self):
		self.name = "Swat Enemy"
		self.description = "Bats an enemy away"
		self.damage = 13
		self.range = 1
		self.melee = True
		self.damage_type = Tags.Physical

	def get_destination(self, target):
		possibles = list(self.caster.level.get_points_in_los(self.caster))
		def is_valid_dest(dest):
			if self.caster.level.get_unit_at(dest.x, dest.y):
				return False
			if distance(dest, target) >= distance(dest, self.caster):
				return False
			if not self.caster.level.can_stand(dest.x, dest.y, target):
				return False
			return True

		possibles = [p for p in possibles if is_valid_dest(p)]
		if possibles:
			return random.choice(possibles)
		else:
			return None

	def cast(self, x, y):
		unit = self.caster.level.get_unit_at(x, y)
		if not unit:
			return
		# If the level is totally full, just whack the guy and call it a day
		unit.deal_damage(self.get_stat('damage'), Tags.Physical, self)
		target = self.get_destination(unit)
		if not target:
			return

		for p in self.caster.level.get_points_in_line(unit, target, find_clear=True):
			self.caster.level.leap_effect(p.x, p.y, Tags.Physical.color, unit)
			yield

		self.caster.level.act_move(unit, target.x, target.y, teleport=True)
