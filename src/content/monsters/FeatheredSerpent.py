from Level import *

from CommonContent import *

import random




def FeatheredSerpent():
	unit = Unit()
	unit.max_hp = 97
	unit.shields = 1

	unit.flying = True

	unit.name = "Feathered Serpent"
	unit.asset_name = "coatl"

	teleport = MonsterTeleport()
	teleport.cool_down = 18
	teleport.range = RANGE_GLOBAL

	heal = HealAlly(25, range=10, tag=Tags.Living)
	heal.cool_down = 9

	abolt = SimpleRangedAttack(damage=3, damage_type=Tags.Arcane, range=5)
	abolt.cool_down = 2
	pbreath = CoatlBreath()

	melee = SimpleMeleeAttack(7)

	unit.spells = [abolt, melee]

	unit.resists[Tags.Poison] = 100
	unit.resists[Tags.Arcane] = 100
	unit.resists[Tags.Holy] = 100
	unit.resists[Tags.Dark] = -100

	unit.tags = [Tags.Living, Tags.Holy, Tags.Arcane]

	return unit


from .CoatlBreath import CoatlBreath
