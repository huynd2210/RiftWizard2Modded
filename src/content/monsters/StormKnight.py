from Level import *

from CommonContent import *

import random


def StormKnight():

	unit = Unit()

	unit.name = "Storm Knight"

	unit.max_hp = 180

	unit.resists[Tags.Physical] = 50
	unit.resists[Tags.Lightning] = 75
	unit.resists[Tags.Ice] = 100

	leap = LeapAttack(damage=10, range=7, damage_type=Tags.Lightning)
	leap.name = "Flash of Lightning"
	leap.cool_down = 7
	unit.spells.append(leap)

	def freeze(caster, target):
		target.apply_buff(FrozenBuff(), 2)
	frost = SimpleBurst(damage=13, radius=2, damage_type=Tags.Ice, onhit=freeze)
	frost.name = "Frost"
	frost.description = "Applies frozen for 2 turns"
	frost.cool_down = 5
	unit.spells.append(frost)

	def make_cloud(caster, target):
		points = [p for p in target.level.get_points_in_ball(target.x, target.y, 1, diag=True) if not target.level.tiles[p.x][p.y].cloud and distance(caster, p) > 0]
		if points:
			point = random.choice(points)
			cloud = random.choice([StormCloud(caster), BlizzardCloud(caster)])
			target.level.add_obj(cloud, point.x, point.y)

	melee = SimpleMeleeAttack(damage=6, onhit=make_cloud)
	melee.name = "Storm Strike"
	melee.description = "Creates thunderstorms and blizzards"
	unit.spells.append(melee)

	unit.tags = [Tags.Ice, Tags.Lightning, Tags.Living]
	
	return unit
