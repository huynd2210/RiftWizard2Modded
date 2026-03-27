import random
from Color import Color, tween_color
from Item import Sprite
from Level import CHAR_SMALL_DOT

class LiquidChasms(object):

	class LiquidTile(object):

		def __init__(self, tile, environment):
			self.environment = environment
			self.sprite = Sprite(247, self.environment.wave_color)

			tile.sprite_override = self.sprite

			self.sprite.bg_color = tween_color(self.environment.bg_min_color, self.environment.bg_max_color, random.random())
			self.pick_water_color()

		def advance(self):
			if random.random() < self.environment.shift_chance:
				self.pick_water_color()

		def pick_water_color(self):
			t = random.random()
			dest_color = tween_color(self.environment.bg_min_color, self.environment.bg_max_color, t)
			self.sprite.bg_color = tween_color(self.sprite.bg_color, dest_color, self.environment.shift_amount)

	# Liquid- put a wave tile in each chasm
	# Each frame, shift each tiles bg color by its color velocity
	# Each frame, chance to change  bg color velocity

	def __init__(self, level):

		self.wave_color = Color(0, 0, 64)

		self.bg_min_color = Color(0, 0, 80)
		self.bg_max_color = Color(0, 0, 150)

		self.shift_amount = .15

		self.shift_chance = .05
		self.tiles = None
		self.level = level

	def advance(self):
		if self.tiles is None:
			self.tiles = [self.LiquidTile(tile, self) for tile in self.level.iter_tiles() if tile.is_chasm]

		for tile in self.tiles:
			tile.advance()



class StarrySkyChasms(object):

	class Star(object):

		def __init__(self, tile, color, lifetime):
			self.tile = tile
			self.sprite = Sprite(CHAR_SMALL_DOT, Color(0, 0, 0) )
			self.lifetime = lifetime
			self.frame = 0
			self.finished = False
			self.tile.sprite_override = self.sprite

			self.color = color

		def advance(self):
			self.frame += 1
			glow = 1

			t = 1.0 - (abs(self.frame - (self.lifetime / 2)) / (self.lifetime / 2.0))
			t = t * t

			self.sprite.color = tween_color(Color(0, 0, 0), self.color, t)

			if self.frame >= self.lifetime:
				self.tile.sprite_override = None
				self.finished = True


	def __init__(self, level):
		self.level = level
		self.star_freq = .00125   # each frame's chance of idle chasms showing glimmering star
		self.stars = {}

		self.star_lifetime = 400
		self.star_lifetime_var = 200

		self.colors = [
			Color(100, 180, 255),
			Color(100, 100, 155),
			Color(50,  150, 255),
			Color(100, 255, 255),
			Color(100, 120, 250)
		]

		self.has_advanced = False


	def advance(self):
		if not self.has_advanced:
			self._warm_up()

		for tile in self.level.iter_tiles():
			self._update_tile(tile)

	def _warm_up(self):
		self.has_advanced = True
		for _ in range(120):
			self.advance()

	def _update_tile(self, tile):
		if tile in self.stars:
			self._handle_existing_star(tile)
		
		if tile.is_chasm and tile not in self.stars:
			self._handle_potential_new_star(tile)

	def _handle_existing_star(self, tile):
		if not tile.is_chasm:
			del self.stars[tile]
			return
		
		star = self.stars[tile]
		star.advance()
		if star.finished:
			del self.stars[tile]

	def _handle_potential_new_star(self, tile):
		if random.random() < self.star_freq:
			self._create_star(tile)

	def _create_star(self, tile):
		color = random.choice(self.colors)
		lifetime = random.randint(self.star_lifetime, self.star_lifetime + self.star_lifetime_var)
		self.stars[tile] = self.Star(tile, color, lifetime)
