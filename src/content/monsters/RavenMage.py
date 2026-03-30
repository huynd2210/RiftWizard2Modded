from Level import *

from CommonContent import *

import random




def RavenMage():
	unit = Unit()
	unit.name = "Raven Mage"
	unit.asset_name = "raven_wizard"
	unit.max_hp = 46
	unit.shields = 2


	windride = MonsterTeleport()
	windride.cool_down = 18
	windride.requires_los = True
	windride.range = 20
	windride.name = "Ride the Wind"
	windride.description = "Teleports to a random tile in line of sight"


	ravens = SimpleSummon(Raven, num_summons=3, cool_down=13)
	blind = RavenBlind()
	flies = CarrionChannel()
	deathtouch = SimpleMeleeAttack(damage=23, damage_type=Tags.Dark)
	deathtouch.name = "Death Touch"

	unit.spells = [ravens, windride, blind, flies, deathtouch]

	unit.tags = [Tags.Living, Tags.Dark]

	return unit


from .CarrionChannel import CarrionChannel
from .Raven import Raven
from .RavenBlind import RavenBlind
