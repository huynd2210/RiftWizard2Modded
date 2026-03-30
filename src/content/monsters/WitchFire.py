from Level import *

from CommonContent import *

import random




def WitchFire():
	unit = Witch()
	unit.name = "Fire Witch"
	unit.asset_name = "witch_fire"
	unit.max_hp += 9

	unit.resists[Tags.Fire] = 50
	unit.resists[Tags.Ice] = -50
	fireghosty = SimpleSummon(GhostFire, num_summons=1, duration=10, cool_down=5)
	

	def burn_ghost(caster, target):
		if target.cur_hp > 0:
			return
		if Tags.Living not in target.tags and Tags.Undead not in target.tags:
			return
		
		p = target.level.get_summon_point(target.x, target.y)
		if p:
			ghost = GhostFire()
			ghost.turns_to_death = 10
			target.level.add_obj(ghost, p.x, p.y)

	fireball = SimpleRangedAttack(damage=5, damage_type=[Tags.Fire, Tags.Dark], range=5, radius=2, onhit=burn_ghost)
	fireball.description = "Slain living and undead units are raised as fire ghosts."
	fireball.name = "Infernal Fireball"

	unit.tags.append(Tags.Fire)
	unit.spells = [fireghosty, fireball]

	return unit


from .GhostFire import GhostFire
from .Witch import Witch
