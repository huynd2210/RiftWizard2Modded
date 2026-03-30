from Level import *

from CommonContent import *

import random




def SilentSpecter():
	unit = Ghost()
	unit.name = "Silent Specter"
	unit.max_hp = 16
	unit.asset_name = 'silent_specter'

	unit.buffs.append(SilenceAura())

	return unit


from .Ghost import Ghost
from .SilenceAura import SilenceAura
