from Level import *

from CommonContent import *

import random




def ZombieMass():
	unit = Unit()
	unit.tags = [Tags.Undead]
	unit.name = "Rotting Mass"
	unit.asset_name = "zombie_mass"
	unit.max_hp = 121

	def onhit(caster, target):
		drain_max_hp(target, 3)

	melee = SimpleMeleeAttack(damage=15, onhit=onhit)
	melee.description = "Removes 3 max hp from the target"
	unit.spells.append(melee)

	unit.buffs.append(SpawnOnDeath(Zombie, 8))
	return unit


from .Zombie import Zombie
