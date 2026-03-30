from Level import *

from CommonContent import *

import random


def AnnihilationGoo():
	unit = Unit()
	unit.asset_name = 'demo1'

	unit.name = "Annihilation Goo"

	unit.resists[Tags.Arcane] = 100
	unit.resists[Tags.Physical] = 50
	unit.resists[Tags.Dark] = 75
	unit.resists[Tags.Fire] = 25
	unit.resists[Tags.Lightning] = 25
	unit.resists[Tags.Ice] = -50
	unit.resists[Tags.Poison] = 100

	unit.tags = [Tags.Arcane, Tags.Slime]

	unit.max_hp = 190
	unit.shields = 2

	unit.stationary = True

	teleport = MonsterTeleport()
	teleport.cool_down = 4
	teleport.requires_los = True
	teleport.range = 100
	teleport.description = "Teleports to a random tile in line of sight"

	tongue = PullAttack(damage=2, range=9, color=Tags.Tongue.color)
	tongue.name = "Tongue Lash"
	aura = DamageAuraBuff(damage=3, damage_type=Tags.Arcane, radius=4)
	unit.buffs.append(aura)

	unit.spells = [teleport, tongue]
	return unit
