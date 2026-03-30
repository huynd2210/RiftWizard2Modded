from Level import *

from CommonContent import *

import random




class TurtleBuff(Buff):

	def on_applied(self, owner):
		self.buff_type = BUFF_TYPE_BLESS
		self.owner_triggers[EventOnDamaged] = self.on_damaged

	def on_damaged(self, event):
		if not self.owner.is_stunned():
			self.owner.apply_buff(TurtleDefenseBonus(), 3)

	def get_tooltip(self):
		return "Withdraws into its shell upon taking damage, gaining 50% physical, fire, and lightning resistance"


from .TurtleDefenseBonus import TurtleDefenseBonus
