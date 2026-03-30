from Level import *

from CommonContent import *

import random




def Mordred():
	unit = Unit()
	unit.name = "Mordred"
	unit.sprite.color = Color(255, 50, 150)
	unit.sprite.char = 'M'

	unit.shields = 7
	unit.gets_clarity = True

	teleport = WizardTeleport()
	
	beam = MonsterVoidBeam()
	beam.cool_down = 3
	beam.range = 30
	beam.name = "Mordred's Gaze"
	
	touch = SimpleMeleeAttack(damage=200, damage_type=Tags.Dark)
	touch.name = "Mordred's Touch"

	corruption = MordredCorruption()
	corruption.forced_difficulty = 19
	unit.spells.append(corruption)
	
	unit.spells.append(teleport)
	unit.spells.append(touch)
	unit.spells.append(beam)
	
	unit.buffs.append(ReincarnationBuff(4))

	unit.max_hp = 697
	unit.resists[Tags.Dark] = 50
	unit.resists[Tags.Poison] = 0
	return unit


from .MonsterVoidBeam import MonsterVoidBeam
from .MordredCorruption import MordredCorruption
from .WizardTeleport import WizardTeleport
