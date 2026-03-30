from Level import *

from CommonContent import *

import random




def FurnaceHound():
	unit = HellHound()
	unit.name = "Furnace Hound"
	unit.asset_name = "hell_hound_furnace"
	unit.tags.append(Tags.Metallic)
	unit.max_hp += 7
	buff = DamageAuraBuff(damage=1, damage_type=Tags.Fire, radius=4)
	buff.name = "Furnace Aura"
	unit.buffs.append(buff)
	unit.spells[0].damage_type = Tags.Physical
	unit.spells[1].damage_type = Tags.Physical
	unit.resists[Tags.Ice] = -50
	return unit


from .HellHound import HellHound
