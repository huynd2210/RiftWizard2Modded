from Level import *

from CommonContent import *

import random




def LightningFlies():
	unit = FlyCloud()
	unit.name = "Lightning Bug Swarm"
	unit.asset_name = "fly_swarm_lightning"
	unit.spells = [SimpleRangedAttack(damage=1, damage_type=Tags.Lightning, range=3)]
	unit.resists[Tags.Lightning] = 75
	unit.tags.append(Tags.Lightning)
	return unit


from .FlyCloud import FlyCloud
