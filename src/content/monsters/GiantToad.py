from Level import *

from CommonContent import *

import random




def GiantToad():

	unit = Unit()
	unit.name = 'Towering Toadbeast'
	unit.asset_name = 'big_toad'
	unit.sprite.char = 'T'
	unit.sprite.color = Color(255, 80, 0)
	unit.max_hp = 85

	unit.buffs.append(TrollRegenBuff())

	tongue_attack = PullAttack(damage=3, range=8, color=Tags.Tongue.color)
	tongue_attack.name = "Tongue Lash"
	unit.spells.append(ToadHop())
	unit.spells.append(SimpleMeleeAttack(damage=15, trample=True))
	unit.spells.append(tongue_attack)
	unit.tags = [Tags.Living, Tags.Nature]
	unit.resists[Tags.Ice] = -50
	return unit


from .ToadHop import ToadHop
