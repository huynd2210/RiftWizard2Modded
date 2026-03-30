from Level import *

from CommonContent import *

import random




def StormSpirit():
	spirit = Unit()
	spirit.max_hp = 36
	spirit.name = "Storm Spirit"

	spirit.sprite.char = 'S'
	spirit.sprite.color = Color(255, 160, 60)

	spirit.buffs.append(SpiritBuff(Tags.Ice))
	spirit.buffs.append(SpiritBuff(Tags.Lightning))

	chaosball = SimpleRangedAttack(damage=11, radius=1, range=6, damage_type=[Tags.Ice, Tags.Lightning])
	chaosball.name = "Storm Blast"

	spirit.spells.append(chaosball)

	spirit.resists[Tags.Ice] = 100
	spirit.resists[Tags.Lightning] = 100

	spirit.tags = [Tags.Ice, Tags.Lightning]
	
	return spirit


from .SpiritBuff import SpiritBuff
