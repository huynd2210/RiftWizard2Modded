from Level import *

from CommonContent import *

import random




def FireSpirit():
	unit = Unit()
	unit.sprite.char = 'S'
	unit.sprite.color = Color(200, 60, 70)
	unit.name = "Fire Spirit"
	unit.description = "Gains 6 HP whenever a fire spell is cast"
	unit.max_hp = 10
	unit.buffs.append(SpiritBuff(Tags.Fire))
	unit.buffs.append(Thorns(4, Tags.Fire))
	unit.resists[Tags.Fire] = 100
	unit.resists[Tags.Ice] = -100
	unit.spells.append(SimpleRangedAttack(name="Spirit Fire", damage=5, range=5, damage_type=Tags.Fire))
	unit.tags = [Tags.Fire]
	return unit


from .SpiritBuff import SpiritBuff
