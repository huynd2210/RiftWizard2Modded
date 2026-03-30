from Level import *

from CommonContent import *

import random




def NightmareTurtle():

	unit = Unit()

	unit.name = "Nightmare Turtle"

	unit.sprite.char = 'T'
	unit.sprite.color = Tags.Arcane.color

	unit.max_hp = 95

	unit.resists[Tags.Dark] = 75
	unit.resists[Tags.Arcane] = 50

	aura = DamageAuraBuff(damage=1, damage_type=[Tags.Arcane, Tags.Dark], radius=7)
	aura.name = "Nightmare Aura"
	unit.buffs.append(aura)
	unit.buffs.append(TurtleBuff())

	unit.spells.append(SimpleMeleeAttack(damage=20))
	unit.tags = [Tags.Dark, Tags.Nature, Tags.Arcane, Tags.Demon]
	return unit


from .TurtleBuff import TurtleBuff
