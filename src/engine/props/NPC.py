import random
from Geometry import Point
from Item import Sprite
from .Prop import Prop

class NPC(Prop):

	def __init__(self, name, description, dialogue, color):
		self.name = name
		self.description = description
		self.dialogue = dialogue
		self.sprite = Sprite(chr(2), color)

	def on_player_enter(self, player):
		self.level.cur_chatter = self

	def advance(self):

		if random.random() < .75:
			return

		move_points = list(self.level.get_adjacent_points(Point(self.x, self.y)))
		random.shuffle(move_points)
		for p in move_points:
			if self.level.tiles[p.x][p.y].prop == None:
				self.level.remove_obj(self)
				self.level.add_obj(self, p.x, p.y)
				return
