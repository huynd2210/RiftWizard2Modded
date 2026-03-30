from Level import *

from CommonContent import *

import random




def ChaosKnight():

	unit = Unit()

	unit.name = "Chaos Knight"

	unit.max_hp = 190

	unit.resists[Tags.Physical] = 75
	unit.resists[Tags.Fire] = 75
	unit.resists[Tags.Lightning] = 75

	unit.sprite.char = 'K'
	unit.sprite.color = Color(255, 155, 55)

	# Melee attack with extra chaos damage
	melee = SimpleMeleeAttack(damage=7)
	melee.onhit = lambda caster, target: extra_chaos_damage(caster, target, melee)
	melee.description = "Deals an additional 5 fire or lightning damage on hit."

	chaosball = SimpleRangedAttack(damage=11, radius=2, range=6, damage_type=[Tags.Fire, Tags.Lightning, Tags.Physical])
	chaosball.name = "Chaos Ball"
	chaosball.cool_down = 3

	unit.spells.append(chaosball)
	unit.spells.append(melee)

	unit.tags = [Tags.Fire, Tags.Lightning, Tags.Living]

	return unit


from .extra_chaos_damage import extra_chaos_damage
