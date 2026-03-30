from Level import *

from CommonContent import *

import random




def Phoenix():

	phoenix = Unit()
	phoenix.max_hp = 250
	phoenix.name = "Phoenix"

	phoenix.tags = [Tags.Fire, Tags.Holy]

	phoenix.sprite.char = 'P'
	phoenix.sprite.color = Tags.Fire.color

	phoenix.buffs.append(PhoenixBuff())
	phoenix.buffs.append(ReincarnationBuff(1))

	phoenix.flying = True

	phoenix.resists[Tags.Fire] = 100
	phoenix.resists[Tags.Dark] = -50

	phoenix.spells.append(SimpleRangedAttack(damage=9, range=5, damage_type=Tags.Fire))
	return phoenix	


from .PhoenixBuff import PhoenixBuff
