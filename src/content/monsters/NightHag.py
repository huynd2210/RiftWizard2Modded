from Level import *

from CommonContent import *

import random




def NightHag():

	hag = Unit()
	hag.max_hp = 84

	hag.name = "Night Hag"

	ghosty = SimpleSummon(Ghost, num_summons=3, duration=10, cool_down=5)
	hag.spells.append(ghosty)

	hag.spells.append(HagDrain())

	sleep_touch = SimpleMeleeAttack(damage=1, damage_type=Tags.Dark, buff=Stun, buff_duration=1)
	sleep_touch.cool_down = 3
	sleep_touch.name = "Sleep Touch"

	hag.spells.append(sleep_touch)

	hag.resists[Tags.Dark] = 75
	hag.resists[Tags.Arcane] = 50
	hag.resists[Tags.Holy] = -50
	hag.resists[Tags.Fire] = -50

	hag.tags = [Tags.Dark, Tags.Arcane, Tags.Undead]
	return hag


from .Ghost import Ghost
from .HagDrain import HagDrain
