from Level import *

from CommonContent import *

import random




def GiantSpider():

	unit = Unit()

	unit.name = "Giant Spider"
	unit.asset_name = "dark_spider"
	unit.max_hp = 14

	unit.sprite.char = 's'
	unit.sprite.color = Color(240, 130, 0)

	unit.buffs.append(SpiderBuff())
	unit.spells.append(SimpleMeleeAttack(2, buff=Poison, buff_duration=10))

	unit.tags = [Tags.Spider, Tags.Living, Tags.Nature]
	unit.resists[Tags.Ice] = -50
	return unit


from .SpiderBuff import SpiderBuff
