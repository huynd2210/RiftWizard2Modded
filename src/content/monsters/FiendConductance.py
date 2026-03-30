from Level import *

from CommonContent import *

import random


class FiendConductance(Buff):
	
	def on_init(self):
		self.name = "Conductivity"
		self.resists[Tags.Lightning] = -100
		self.color = Tags.Lightning.color
		self.asset = ['status', 'conductance']
		self.buff_type = BUFF_TYPE_CURSE
