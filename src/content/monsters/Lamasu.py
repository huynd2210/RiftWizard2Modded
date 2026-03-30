from Level import *

from CommonContent import *

import random


def Lamasu():

	unit = Unit()
	unit.name = "Lamasu"
	unit.max_hp = 200
	unit.shields = 3

	unit.resists[Tags.Physical] = 50
	unit.resists[Tags.Arcane] = 50
	unit.resists[Tags.Dark] = 50
	unit.resists[Tags.Holy] = 75

	unit.sprite.char = 'L'
	unit.sprite.color = Color(255, 220, 100)

	unit.flying = True

	unit.spells.append(SimpleMeleeAttack(damage=5))
	leap = LeapAttack(damage=6, range=10)
	leap.name = "Charge"
	unit.spells.append(leap)
	unit.buffs.append(HealAuraBuff(heal=5, radius=6))

	unit.tags = [Tags.Nature, Tags.Living, Tags.Holy]

	return unit
