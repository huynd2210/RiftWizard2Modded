from Level import *

from CommonContent import *

import random


from .BreathWeapon import BreathWeapon

class VoidBreath(BreathWeapon):

	def __init__(self):
		BreathWeapon.__init__(self)
		self.name = "Void Breath"
		self.damage = 9
		self.damage_type = Tags.Arcane
		self.requires_los = False
		self.ignore_walls = True

	def get_description(self):
		return "Breathes a cone of void dealing arcane damage and melting walls"

	def per_square_effect(self, x, y):

		if not self.caster.level.tiles[x][y].is_chasm:
			self.caster.level.make_floor(x, y)
		
		self.caster.level.deal_damage(x, y, self.damage, Tags.Arcane, self)


from .Breath import Breath
