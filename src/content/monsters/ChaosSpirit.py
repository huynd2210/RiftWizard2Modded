from Level import *

from CommonContent import *

import random




def ChaosSpirit():
	spirit = Unit()
	spirit.max_hp = 36
	spirit.name = "Chaos Spirit"

	spirit.sprite.char = 'S'
	spirit.sprite.color = Color(255, 160, 60)

	spirit.buffs.append(SpiritBuff(Tags.Fire))
	spirit.buffs.append(SpiritBuff(Tags.Lightning))

	chaosball = SimpleRangedAttack(damage=11, radius=1, range=6, damage_type=[Tags.Fire, Tags.Lightning])
	chaosball.name = "Chaos Blast"

	spirit.spells.append(chaosball)

	spirit.resists[Tags.Fire] = 100
	spirit.resists[Tags.Lightning] = 100

	spirit.tags = [Tags.Fire, Tags.Lightning]
	
	return spirit


from .SpiritBuff import SpiritBuff
