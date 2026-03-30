from Level import *

from CommonContent import *

import random




class WizardTeleport(Spell):

	def on_init(self):
		self.range = 0
		self.name = "Void Tango"
		self.cool_down = 11
		self.requires_los = False
		self.description = "Mordred teleports to a random tile.\nThe Wizard is teleported to Mordred's old location."

	def cast(self, x, y):
		old_loc = Point(self.caster.x, self.caster.y)
		choices = [t for t in self.caster.level.iter_tiles() if t.can_walk and not t.unit]
		
		if choices:
			target = random.choice(choices)
			for p in self.caster.level.get_points_in_line(self.caster, target):
				self.caster.level.leap_effect(p.x, p.y, Color(216, 27, 96), self.caster)
				yield
			self.caster.level.act_move(self.caster, target.x, target.y, teleport=True)

		
		for p in self.caster.level.get_points_in_line(self.caster.level.player_unit, old_loc):
			self.caster.level.leap_effect(p.x, p.y, Color(2, 136, 209), self.caster.level.player_unit)
			yield

		if self.caster.level.can_move(self.caster.level.player_unit, old_loc.x, old_loc.y, teleport=True):
			self.caster.level.act_move(self.caster.level.player_unit, old_loc.x, old_loc.y, teleport=True)


from .Mordred import Mordred
