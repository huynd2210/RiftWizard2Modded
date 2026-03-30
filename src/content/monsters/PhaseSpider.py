from Level import *

from CommonContent import *

import random




def PhaseSpider():

	unit = Unit()

	unit.name = "Aether Spider"
	unit.asset_name = "aether_spider"
	unit.max_hp = 14
	unit.shields = 1

	unit.resists[Tags.Arcane] = 100
	unit.resists[Tags.Physical] = 75
	unit.resists[Tags.Ice] = -50

	unit.sprite.char = 's'
	unit.sprite.color = Color(30, 240, 230)

	unit.buffs.append(SpiderBuff())
	unit.buffs.append(TeleportyBuff(chance=.5, radius=7))
	unit.spells.append(SimpleMeleeAttack(4, damage_type=Tags.Arcane, buff=Poison, buff_duration=10))

	unit.tags = [Tags.Spider, Tags.Living, Tags.Arcane]

	return unit


from .SpiderBuff import SpiderBuff
