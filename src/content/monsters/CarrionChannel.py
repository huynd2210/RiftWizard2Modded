from Level import *

from CommonContent import *

import random




class CarrionChannel(Spell):

	def on_init(self):
		self.name = "Carrion Channel"
		self.description = "Summons 2 fly swarms each turn.\nCan channel for 5 turns."
		self.cool_down = 15
		self.max_channel = 5
		self.minion_duration = 10
		self.range = 7
		self.num_summons = 2

	def get_ai_target(self):
		# cast it... vaguely near enemies
		return self.get_corner_target(6)

	def cast(self, x, y, channel_cast=False):
		if self.max_channel and not channel_cast:
			self.caster.apply_buff(ChannelBuff(self.cast, Point(x, y)), self.max_channel)
			return

		for i in range(self.num_summons):
			unit = FlyCloud()
			unit.turns_to_death = self.minion_duration
			self.summon(unit, Point(x, y), sort_dist=False)
			yield


from .FlyCloud import FlyCloud
