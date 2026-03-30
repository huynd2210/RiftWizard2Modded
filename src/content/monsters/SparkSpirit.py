from Level import *

from CommonContent import *

import random




def SparkSpirit():
	unit = Unit()
	unit.sprite.char = 'S'
	unit.sprite.color = Color(190, 190, 250)
	unit.name = "Spark Spirit"
	unit.description = "Fires projectiles"
	unit.max_hp = 10
	unit.buffs.append(SpiritBuff(Tags.Lightning))
	unit.buffs.append(Thorns(4, Tags.Lightning))
	unit.resists[Tags.Lightning] = 100
	unit.spells.append(SimpleRangedAttack(name="Spirit Spark", damage=5, range=5, damage_type=Tags.Lightning))
	unit.tags = [Tags.Lightning]
	return unit


from .SpiritBuff import SpiritBuff
