"""Visual effects: LeapEffect, ProjectileEffect."""
import pygame
from Game import *

class LeapEffect(object):

	def __init__(self, x, y, unit, color, duration=7):
		colors = [tween_color(color, Color(0, 0, 0), i / duration) for i in range(duration)]

		anim = unit.Transform_Anim or unit.Anim 
		if anim:
			self.sprites = [anim.sheet.get_glow_frame(ANIM_ATTACK, 0, color, flipped=unit.sprite.face_left, outline=True) for color in colors]
		else:
			self.sprites = None
			self.finished = True
		self.frame = 0
		self.duration = duration
		self.finished = False
		self.x = x
		self.y = y

	def draw(self, display):
		if self.sprites:
			display.blit(self.sprites[self.frame], (self.x * SPRITE_SIZE, self.y * SPRITE_SIZE))
		self.frame += 1
		if self.frame >= self.duration:
			self.finished = True

class ProjectileEffect(object):

	def __init__(self, x, y, sprite, origin, dest, proj_color=None, duration=4):
		# Todo: rotate sprite

		if proj_color and proj_color != Color(0, 0, 0):
			sprite = sprite.copy()
			sprite.fill(proj_color.to_tup(), special_flags=pygame.BLEND_RGBA_MIN)

		flip_x = origin.x > dest.x
		flip_y = origin.y < dest.y

		rotate = abs(origin.y - dest.y) > abs(origin.x - dest.x)

		def get_faded(sprite, i):

			s = sprite
			if rotate:
				s = pygame.transform.rotate(sprite, 90)

			s = pygame.transform.flip(s, flip_x, flip_y)
			
			# Fade the sprite to the requested level
			fade_color = tween_color(Color(255, 255, 255), Color(0, 0, 0), i / duration) 
			s.fill(fade_color.to_tup(), special_flags=pygame.BLEND_RGB_MIN)
			
			return s

		self.sprites = [get_faded(sprite, i) for i in range(duration)]
		self.frame = 0
		self.duration = duration
		self.finished = False
		self.x = x
		self.y = y

	def draw(self, display):
		display.blit(self.sprites[self.frame], (self.x * SPRITE_SIZE, self.y * SPRITE_SIZE))
		self.frame += 1
		if self.frame >= self.duration:
			self.finished = True
