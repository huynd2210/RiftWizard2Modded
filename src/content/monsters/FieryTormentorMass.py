from Level import *

from CommonContent import *

import random




def FieryTormentorMass():
	unit = FieryTormentor()
	unit.name = "Fiery Tormenting Mass"
	unit.asset_name = "tormentor_fiery_mass"
	unit.max_hp += 17
	unit.buffs.append(SpawnOnDeath(FieryTormentor, 3))
	return unit


from .FieryTormentor import FieryTormentor
