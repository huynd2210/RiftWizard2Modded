from Level import *

from CommonContent import *

import random




def SpikeBallCopper():
	unit = SpikeBall()
	unit.name = "Copper Spike Ball"
	unit.asset_name = "rolling_spike_ball_copper"

	unit.buffs.append(DamageAuraBuff(damage_type=Tags.Lightning, damage=3, radius=2))
	return unit


from .SpikeBall import SpikeBall
