from Level import *

from CommonContent import *

import random




def GlassButterfly():
	demon = ButterflyDemon()
	demon.name = "Glass Butterfly"
	demon.sprite.char = 'B'
	demon.sprite.color = Tags.Arcane.color
	demon.shields = 16
	demon.tags.append(Tags.Glass)
	return demon


from .ButterflyDemon import ButterflyDemon
