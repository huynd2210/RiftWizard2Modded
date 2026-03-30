from Level import *

from CommonContent import *

import random




def Vampire():

	unit = Unit()

	unit.name = "Vampire"

	unit.sprite.char = 'V'
	unit.sprite.color = Tags.Dark.color

	unit.resists[Tags.Fire] = -100

	unit.max_hp = 32
	unit.flying = True

	melee = SimpleMeleeAttack(damage=7, damage_type=Tags.Dark, drain=True)
	melee.name = "Drain Life"
	melee.get_description = lambda : "Drains life"
	unit.spells.append(melee)
	unit.tags = [Tags.Undead, Tags.Dark]
	unit.buffs.append(RespawnAs(VampireBat))
	return unit


from .VampireBat import VampireBat
