from Level import *

from CommonContent import *

import random




def Fearface():
	unit = Troubler()
	unit.name = "Fearface"
	unit.asset_name = 'fearface'

	unit.resists[Tags.Dark] = 100
	unit.tags = [Tags.Arcane, Tags.Undead]

	fearbolt = SimpleRangedAttack(damage=2, range=10, damage_type=Tags.Dark)
	fearbolt.onhit = lambda caster, target: randomly_teleport(target, 3)
	fearbolt.name = "Fear Bolt"
	fearbolt.buff = FearBuff
	fearbolt.buff_duration = 2
	fearbolt.description = "Teleports victims randomly up to 3 tiles away and inflicts fear for 2 turns"

	unit.spells = [fearbolt]

	return unit


from .Troubler import Troubler
