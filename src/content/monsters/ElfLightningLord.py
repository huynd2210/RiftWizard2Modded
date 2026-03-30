from Level import *

from CommonContent import *

import random




def ElfLightningLord():
	unit = Unit()
	unit.name = "Aelf Lightning Artist"
	unit.asset_name = "aelf_lightning_lord"
	unit.sprite.char = 'e'
	unit.sprite.color = Tags.Lightning.color
	unit.max_hp = 27
	unit.shields = 2
	unit.resists[Tags.Dark] = 50
	unit.resists[Tags.Lightning] = 100
	unit.spells.append(SimpleMeleeAttack(damage=10, damage_type=Tags.Lightning))
	unit.spells.append(MonsterChainLightning())
	unit.tags = [Tags.Living, Tags.Lightning, Tags.Dark]
	return unit


from .MonsterChainLightning import MonsterChainLightning
