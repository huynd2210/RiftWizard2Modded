from Level import *

from CommonContent import *

import random


def BossMonster(spawn_func):
	unit = spawn_func()
	unit.max_hp *= 6
	unit.shields *= 2

	for spell in unit.spells:
		if hasattr(spell, 'damage'):
			spell.damage *= 2
			spell.damage += 5

	unit.name = "Boss %s" % unit.name
	unit.is_boss = True
	return unit
