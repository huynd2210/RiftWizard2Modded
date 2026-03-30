from Level import *

from CommonContent import *

import random


def GoatHead():

	unit = Unit()

	unit.name = "Goatia"
	unit.asset_name = "floating_goat_head"
	unit.max_hp = 17

	unit.stationary = True
	unit.flying = True

	leap_attack = LeapAttack(damage=5, range=7)
	leap_attack.cool_down = 2
	leap_random = MonsterTeleport()
	leap_random.cool_down = 2
	leap_random.range = 7

	unit.spells = [leap_attack, leap_random]
	unit.buffs.append(DeathExplosion(damage=5, radius=1, damage_type=Tags.Dark))
	unit.tags = [Tags.Demon, Tags.Nature]
	
	unit.resists[Tags.Dark] = 50

	return unit
