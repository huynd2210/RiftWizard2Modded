from Level import *

from CommonContent import *

import random




def Redcap():
	unit = Unit()
	unit.name = "Redcap"
	unit.max_hp = 14
	unit.shields = 1
	unit.resists[Tags.Fire] = 75
	unit.resists[Tags.Arcane] = 50
	unit.resists[Tags.Ice] = -50

	unit.tags = [Tags.Living, Tags.Arcane, Tags.Fire]

	def summon_thorn(caster, target):
		thorn = RedMushboom()
		p = caster.level.get_summon_point(target.x, target.y, 2)
		if p:
			caster.level.summon(unit, thorn, p)

	attack = SimpleRangedAttack(damage=1, range=4, damage_type=Tags.Physical, onhit=summon_thorn, cool_down=2)
	attack.description = "Summons a red mushboom near the target"
	attack.name = "Fire Seed"
	
	unit.spells.append(attack)
	return unit


from .RedMushboom import RedMushboom
