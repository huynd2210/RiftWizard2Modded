"""Image loading, caching, recoloring, and glow utilities."""
import os
import pygame
from Game import *

image_cache = {}

def get_image(asset, fill_color=None, alphafy=False, recolor_primary=None, recolor_secondary=None):
	assert(asset)
	assert(isinstance(asset, list))
	assert(isinstance(asset[0], str))

	# First check 
	path = os.path.join('rl_data', *asset) + '.png'
	key = (path, fill_color, alphafy, recolor_primary, recolor_secondary)
	if key in image_cache:
		return image_cache[key]

	# If the path cannot be resolved in the main data directory, try treating it as a mod path
	if not os.path.exists(path):
		mod_path = os.path.join('mods', *asset) + '.png'
		if os.path.exists(mod_path):
			path = mod_path
		
	if not os.path.exists(path):
		# Todo- cache None?
		return None

	image = pygame.image.load(path)

	if alphafy:
		image.set_colorkey((0, 0, 0))

	if fill_color:
		image.fill(fill_color, special_flags=pygame.BLEND_RGBA_MIN)
		image_cache[(path, fill_color)] = image

	if recolor_primary:
		do_recolor_primary(image, recolor_primary.to_tup())

	if recolor_secondary:
		do_recolor_secondary(image, recolor_secondary.to_tup())

	image_cache[key] = image

	return image_cache[key]

def do_recolor_primary(image, new_color):
	return recolor_nth_color(image, new_color, n=0)

def do_recolor_secondary(image, new_color):
	return recolor_nth_color(image, new_color, n=1)

def recolor_nth_color(image, new_color, n):
	color_counts = {}
	for i in range(image.get_width()):
		for j in range(image.get_height()):
			cur_color = image.get_at((i, j))
			if cur_color.a == 0:
				continue
			if cur_color.r == cur_color.g == cur_color.b == 0:
				continue
			if not tuple(cur_color) in color_counts:
				color_counts[tuple(cur_color)] = 0
			color_counts[tuple(cur_color)] += 1

	colors = [color for color, freq in sorted(color_counts.items(), key=lambda t: t[1], reverse=True)]
	# If n > number of colors, return original image

	if n > len(colors):
		return image

	nth_color = colors[n]

	for i in range(image.get_width()):
		for j in range(image.get_height()):
			cur_color = image.get_at((i, j))
			if cur_color == nth_color:
				image.set_at((i, j), new_color)

	return image

def get_spell_asset(spell):
	if spell.asset:
		asset = spell.asset
	elif isinstance(spell, Item):
		asset = ['tiles', 'items', 'animated', spell.name.lower().replace(' ', '_')]
	else:
		asset = ['UI', 'spell skill icons', spell.name.lower().replace(' ', '_')]
	return asset

def get_unit_asset(unit):

	if unit.asset:
		return unit.asset

	name = unit.get_asset_name()

	if "skeletal" in name:
	
		if unit.stationary:
			name = "skeletal_stationary"
		elif unit.flying:
			name = 'skeletal_flying' 
		else:
			name = "skeletal"

	if unit.is_lair:
		name = "lair"

	return ['char', name]

def pixel_is_empty(p):
	if p.a == 0:
		return True
	if p.r == p.g == p.b == 0:
		return True
	return False

def get_glow(surface, color, outline=False, radius=0):

	from RiftWizard2 import SPRITE_SIZE
	frame_size = SPRITE_SIZE + (2*radius*SPRITE_SIZE)
	glow_frame = pygame.Surface((frame_size+2, frame_size+2), flags=pygame.SRCALPHA)

	for i in range(0, frame_size):
		for j in range(0, frame_size):
			c = surface.get_at((i, j))
			
			if pixel_is_empty(c):
				continue

			if outline:
				for src_p in [(i-1, j), (i+1, j), (i, j-1), (i, j+1)]:
					dst_p = (src_p[0] + 1, src_p[1] + 1)

					# Out of bounds of original sprite- consider empty, colorize
					if src_p[0] < 0 or src_p[0] >= surface.get_width() or src_p[1] < 0 or src_p[1] >= surface.get_height():
						glow_frame.set_at(dst_p, color.to_tup())

					# In bounds- colorize if empty
					elif pixel_is_empty(surface.get_at(src_p)):
						glow_frame.set_at(dst_p, color.to_tup())
			else:
				glow_frame.set_at((i, j), color.to_tup())

	return glow_frame
