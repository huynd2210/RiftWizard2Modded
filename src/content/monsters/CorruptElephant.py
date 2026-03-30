from Level import *

from CommonContent import *

import random


def CorruptElephant():
	unit = Unit()
	unit.max_hp = 55
	unit.shields = 1

	unit.name = "Purple Pachyderm"
	unit.asset_name = "elephant_dark"

	unit.tags = [Tags.Arcane, Tags.Dark, Tags.Living]

	unit.spells.append(SimpleMeleeAttack(12, trample=True))

	unit.buffs.append(DamageAuraBuff(damage=1, radius=4, damage_type=[Tags.Dark, Tags.Arcane]))
	unit.buffs.append(Thorns(5, Tags.Dark))

	unit.resists[Tags.Physical] = 50
	unit.resists[Tags.Arcane] = 100
	unit.resists[Tags.Dark] = 100

	return unit
