from Level import *

from CommonContent import *

import random




def MetalMantis():

	mantis = Unit()
	mantis.name = "Metal Mantis"
	mantis.asset_name = "mantis_metal"
	mantis.max_hp = 12

	mantis.spells.append(SimpleMeleeAttack(damage=6))
	mantis.spells.append(LeapAttack(damage=6, range=4))	

	mantis.tags = [Tags.Construct, Tags.Metallic]

	return mantis


from .Mantis import Mantis
