from Level import *

from CommonContent import *

import random




def SteelSpider():

	unit = Unit()

	unit.name = "Steel Spider"
	unit.asset_name = "steel_spider"
	unit.max_hp = 14

	unit.buffs.append(SpiderBuff())
	unit.spells.append(SimpleMeleeAttack(6, buff=Poison, buff_duration=10))

	unit.tags = [Tags.Spider, Tags.Construct, Tags.Metallic]

	return unit


from .SpiderBuff import SpiderBuff
