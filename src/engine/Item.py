"""
Item class and Sprite helper class.

Sprite is a simple display representation (character + color).
Item represents consumable/equippable game items with optional spell effects.
"""
import os
from collections import namedtuple
from Color import Color

# ---------------------------------------------------------------------------
# Sprite - simple visual representation
# ---------------------------------------------------------------------------

class Sprite:
	def __init__(self, char, color=Color()):
		self.char = char
		self.color = color
		self.bg_color = None
		self.face_left = False

# ---------------------------------------------------------------------------
# Action namedtuples
# ---------------------------------------------------------------------------

MoveAction = namedtuple("MoveAction", "x y")
CastAction = namedtuple("CastAction", "spell x y")
PassAction = namedtuple("PassAction", "")
StunnedAction = namedtuple("StunnedAction", "buff duration")

# ---------------------------------------------------------------------------
# Item class
# ---------------------------------------------------------------------------

class Item(object):

	def __init__(self):
		self.sprite = Sprite("!", Color(255, 255, 255))
		self.buff = None
		self.name = "Unnamed Item"
		self.description = "Undescribed Item"
		self.cost = 1
		self.visible = True
		self.spell = None
		self.quantity = 1
		self.asset = None

	def set_spell(self, spell):
		spell.range = 0
		spell.on_init()
		if spell.range == 0:
			spell.self_cast = True
		self.spell = spell
		spell.item = self
		spell.name = self.name

		if not spell.description:
			spell.description = self.description

	def get_asset(self):
		asset = ['tiles', 'items', 'animated', self.name.lower().replace(' ', '_')]
		# use generic trinket asset if specific asset is not present
		if not os.path.exists(os.path.join('rl_data', *asset) + '.png'):
			asset = ['tiles', 'items', 'animated', 'trinket']
		
		return asset
