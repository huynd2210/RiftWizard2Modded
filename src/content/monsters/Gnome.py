from Level import *

from CommonContent import *

import random




def Gnome():
	unit = Unit()
	unit.name = "Gnome"
	unit.sprite.char = 'g'
	unit.sprite.color = Color(50, 255, 150)
	unit.max_hp = 10
	unit.shields = 1

	unit.resists[Tags.Arcane] = 50

	def summon_thorn(caster, target):
		thorn = FaeThorn()
		p = caster.level.get_summon_point(target.x, target.y, 1.5)
		if p:
			caster.level.summon(unit, thorn, p)

	attack = SimpleRangedAttack(damage=1, range=4, damage_type=Tags.Physical, onhit=summon_thorn)
	attack.description = "Summons a fae thorn adjacent to the target"
	attack.name = 'Thorn Bolt'
	unit.spells.append(attack)

	unit.tags = [Tags.Living, Tags.Nature, Tags.Arcane]
	return unit


from .FaeThorn import FaeThorn
