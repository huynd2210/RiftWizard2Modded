from Level import *

from CommonContent import *

import random




def StarfireChimera():

	unit = Unit()
	unit.max_hp = 26

	unit.resists[Tags.Fire] = 75
	unit.resists[Tags.Arcane] = 75

	unit.name = "Starfire Chimera"

	fire = SimpleRangedAttack(damage=5, range=5, radius=2, damage_type=Tags.Fire, cool_down=2)
	fire.name = "Fire"
	void = SimpleRangedAttack(damage=5, beam=True, range=5, melt=True, damage_type=Tags.Arcane, cool_down=2)
	void.name = "Void"
	unit.spells = [fire, void]
	unit.tags = [Tags.Arcane, Tags.Fire, Tags.Living]

	unit.buffs.append(RespawnAs(StarLion))
	unit.buffs.append(RespawnAs(FireSnake))

	return unit


from .FireSnake import FireSnake
from .StarLion import StarLion
