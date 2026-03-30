from Level import *

from CommonContent import *

import random




def VoidHag():

	hag = Unit()
	hag.name = "Dream Hag"
	hag.asset_name = "night_hag_2"
	hag.max_hp = 67
	hag.shields = 2

	sleep_touch = SimpleMeleeAttack(damage=1, damage_type=Tags.Dark, buff=Stun, buff_duration=1)
	sleep_touch.cool_down = 3
	sleep_touch.name = "Sleep Touch"

	hag.spells.append(HagSwap())
	hag.spells.append(sleep_touch)

	hag.resists[Tags.Dark] = 50
	hag.resists[Tags.Arcane] = 75
	hag.resists[Tags.Holy] = -50
	hag.resists[Tags.Fire] = -50


	hag.buffs.append(ShieldRegenBuff(2, 2))

	hag.tags = [Tags.Dark, Tags.Arcane, Tags.Living]
	return hag


from .HagSwap import HagSwap
