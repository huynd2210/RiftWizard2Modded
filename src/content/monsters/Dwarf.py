from Level import *

from CommonContent import *

import random


def Dwarf():
	unit = Unit()
	unit.name = "Duergar"
	unit.sprite.char = 'd'
	unit.sprite.color = Color(128, 122, 60)
	unit.max_hp = 25
	unit.resists[Tags.Physical] = 50
	unit.resists[Tags.Dark] = 50
	unit.resists[Tags.Lightning] = -50
	crossbow = SimpleRangedAttack(damage=8, range=16, damage_type=Tags.Physical, proj_name="duergar_bolt")
	crossbow.name = "Crossbow"
	crossbow.cool_down = 5
	sword = SimpleMeleeAttack(damage=3)
	sword.name = "Short Sword"
	unit.spells.append(crossbow)
	unit.spells.append(sword)
	unit.tags = [Tags.Living, Tags.Dark]
	return unit
