import pygame
import math
from copy import copy
import SteamAdapter
import UIConstants
from UIConstants import *
from image_utils import *
from CommonContent import SimpleMeleeAttack
import RiftWizard2

def get_main_view():
	if UIConstants.main_view:
		return UIConstants.main_view
	return RiftWizard2.main_view

class SpriteSheet(object):

	def __init__(self, param, color=None, lair_colors=None, radius=0, recolor_primary=None):
		self.color = color
		self.param = param
		self.radius = radius
		self.recolor_primary = recolor_primary

		assert(param)       

		if isinstance(param, Sprite):
			self.image = self.make_ascii_sprite(param)
		elif isinstance(param, list):
			self.image = get_image(param, recolor_primary=recolor_primary)
		else:
			# Unsupported sprite sheet param type
			assert(False)

		frame_size = SPRITE_SIZE * (1 + (radius*2))
		assert(self.image.get_width() % frame_size == 0)

		if self.color:
			self.image.fill(color, special_flags=pygame.BLEND_RGBA_MIN)
		
		# For lair colors- replace (255, 0, 0) with first, replace (0, 255, 0) with second
		if lair_colors:
			self.image = self.image.copy()
			for i in range(self.image.get_width()):
				for j in range(self.image.get_height()):
					cur_color = self.image.get_at((i, j)) 
					if cur_color == COLOR_LAIR_PRIMARY:
						self.image.set_at((i, j), lair_colors[0])
					elif cur_color == COLOR_LAIR_SECONDARY:
						self.image.set_at((i, j), lair_colors[1])

		self.anim_frames = {k: [] for k in [ANIM_ATTACK, ANIM_FLINCH, ANIM_IDLE]}
		self.anim_frames_flipped = {k: [] for k in [ANIM_ATTACK, ANIM_FLINCH, ANIM_IDLE]}

		self.glow_frames = {k: [] for k in [ANIM_ATTACK, ANIM_FLINCH, ANIM_IDLE]}
		self.glow_frames_flipped = {k: [] for k in [ANIM_ATTACK, ANIM_FLINCH, ANIM_IDLE]}

		self.ally_frames = {k: [] for k in [ANIM_ATTACK, ANIM_FLINCH, ANIM_IDLE]}
		self.ally_frames_flipped = {k: [] for k in [ANIM_ATTACK, ANIM_FLINCH, ANIM_IDLE]}

		self.anim_lengths = {}

		image_anims = self.image.get_height() // frame_size

		for anim in [ANIM_ATTACK, ANIM_FLINCH, ANIM_IDLE]:

			frames = 0
			for i in range(self.image.get_width() // frame_size):
				subimage_y = min(anim, image_anims - 1) * frame_size   
				subimage = self.image.subsurface(pygame.Rect(frame_size * frames, subimage_y, frame_size, frame_size))
				pixels = [subimage.get_at((i, j)) for i in range(0, frame_size) for j in range(0, frame_size)]
				if all(p.a == 0 for p in pixels):
					break
				frames += 1
				self.anim_frames[anim].append(subimage)
				self.anim_frames_flipped[anim].append(pygame.transform.flip(subimage, True, False))

			self.anim_lengths[anim] = frames

		self.glow_cache = {}

	

	def get_glow_frame(self, anim, frame, color, flipped, outline=False):
		key = (anim, frame, color, flipped, outline) 
		if key in self.glow_cache:
			return self.glow_cache[key]

		frame_dict = self.anim_frames if not flipped else self.anim_frames_flipped

		# Default to idle frame 1 if requested frame does not exist
		if anim not in frame_dict or len(frame_dict[anim]) <= frame:
			frame = self.anim_frames[ANIM_IDLE][0]
		else:
			frame = frame_dict[anim][frame]

		glow_frame = get_glow(frame, color, outline, radius=self.radius)
		self.glow_cache[key] = glow_frame

		return glow_frame

	def make_ascii_sprite(self, ascii_sprite):
		image = pygame.Surface((SPRITE_SIZE, SPRITE_SIZE*3))
		image.fill((0, 0, 0, 0))
		color = ascii_sprite.color.to_tup()
		if color == (0, 0, 0):
			color = (255, 255, 255)

		flinch = get_main_view().font.render(ascii_sprite.char, False, color)
		attack = get_main_view().font.render(ascii_sprite.char, False, color)
		idle = get_main_view().font.render(ascii_sprite.char, False, color)

		for cur_image, anim in [(flinch, ANIM_FLINCH), (idle, ANIM_IDLE), (attack, ANIM_ATTACK)]:
			x_margin = (SPRITE_SIZE - cur_image.get_width()) // 2 + 1
			y_margin = SPRITE_SIZE - cur_image.get_height()
			image.blit(cur_image, (x_margin, SPRITE_SIZE*anim))
		return image

	def get_lair_colors(self):

		pixels = []
		image = self.anim_frames[ANIM_IDLE][0]
		for i in range(image.get_width()):
			for j in range(image.get_height()):
				pixel = image.get_at((i, j))
				if pixel[3]:
					pixels.append(pixel)


		first = max(pixels, key = pixels.count)
		other_colors = [p for p in pixels if p != first]
		if other_colors:
			second = max([p for p in pixels if p != first], key = pixels.count)
		else:
			second = first

		return tuple(first), tuple(second)

	def __reduce__(self):
		return (SpriteSheet, (self.param, self.color))

class UnitSprite(object):

	def __init__(self, unit, sprite_sheet, view, boss_glow=False):
		self.anim = ANIM_IDLE
		self.anim_frame = 0
		self.anim_subframe = 0
		self.unit = unit
		self.view = view

		# Register for events if the unit is on a level otherwise do not
		if hasattr(unit, "level"):
			self.unit.level.event_manager.register_entity_trigger(EventOnSpellCast, unit, self.on_attack)
			self.unit.level.event_manager.register_entity_trigger(EventOnItemUsed, unit, self.on_item_used)
			self.unit.level.event_manager.register_entity_trigger(EventOnDamaged, unit, self.on_damaged)
			self.unit.level.event_manager.register_entity_trigger(EventOnMoved, unit, self.on_moved)
			self.unit.level.event_manager.register_entity_trigger(EventOnDeath, unit, self.on_death)
			self.unit.level.event_manager.register_entity_trigger(EventOnItemPickup, unit, self.on_item)

		self.sheet = sprite_sheet
		self.slide_frames = 0

		self.hit_flashes_shown = 0
		self.hit_flash_sub_frame = 0
		self.hit_flash_colors = []

		self.boss_glow = boss_glow

		self.finished = False

		self.is_death_flash = False
 
	def unregister(self):
		self.unit.level.event_manager.unregister_entity_trigger(EventOnSpellCast, self.unit, self.on_attack)
		self.unit.level.event_manager.unregister_entity_trigger(EventOnDamaged, self.unit, self.on_damaged)
		self.unit.level.event_manager.unregister_entity_trigger(EventOnMoved, self.unit, self.on_moved)
		self.unit.level.event_manager.unregister_entity_trigger(EventOnDeath, self.unit, self.on_death)
		self.unit.level.event_manager.unregister_entity_trigger(EventOnItemPickup, self.unit, self.on_item)

	def advance(self):
		self.anim_subframe += 1

		if self.anim_subframe >= SUB_FRAMES[self.anim]:
			self.anim_subframe = 0
			self.anim_frame += 1
			if self.anim_frame >= self.sheet.anim_lengths[self.anim]:
				# For now always go back to idle.  So idle loops, and other anims return to idle.
				self.anim = ANIM_IDLE
				self.anim_frame = 0


		# Synchronize idle anims
		if self.anim == ANIM_IDLE:
			self.anim_frame = UIConstants.idle_frame  % self.sheet.anim_lengths[self.anim]
			# Prevent flashing of placeholders
			if self.anim_frame >= self.sheet.anim_lengths[self.anim]:
				self.anim_frame = 0
			# freeze stunned creature
			if self.unit.anim_is_frozen():
				self.anim_frame = 0

		if hasattr(self.unit, 'level'):
			self.last_position = Point(self.unit.x, self.unit.y)
		if self.slide_frames:
			self.slide_frames -= 1

		# Channelers always in attack, and always ready to snap out of it
		if self.unit.has_buff(ChannelBuff):
			self.anim == ANIM_ATTACK
			self.anim_subframe = SUB_FRAMES[ANIM_ATTACK] - 2

	def on_item_used(self, evt):
		get_main_view().play_sound("item_use")

	def on_attack(self, evt):

		if not evt.spell.animate:
			return

		# Do not try to play attack anim if it does not exist
		if not self.sheet.anim_lengths.get(ANIM_ATTACK, None):
			return

		self.anim = ANIM_ATTACK
		self.anim_frame = 0
		self.anim_subframe = 0

		if type(evt.spell) not in [SimpleMeleeAttack]:
			if self.unit.is_player_controlled:
				if Tags.Conjuration in evt.spell.tags:
					get_main_view().play_sound("summon_3")
				elif Tags.Translocation in evt.spell.tags:
					get_main_view().play_sound("teleport_3")
				elif Tags.Word in evt.spell.tags:
					get_main_view().play_sound("sorcery_5")
				elif Tags.Sorcery in evt.spell.tags:
					get_main_view().play_sound("sorcery_ally")
				elif Tags.Enchantment in evt.spell.tags:
					get_main_view().play_sound("enchant_2")

			else:
				get_main_view().play_sound("sorcery_enemy")


	def on_damaged(self, evt):
		color = Color(255, 255, 255) if self.unit.is_alive() else Color(255, 0, 0)
		self.hit_flash_colors = [color]
		self.hit_flash_sub_frame = 0
		self.hit_flashes_shown = 0

		# sound
		if self.unit.is_player_controlled:
			get_main_view().play_sound("hit_4")
		else:
			get_main_view().play_sound("hit_enemy")

	def on_moved(self, evt):
		# Dont slide teleports
		if evt.teleport:
			return
		self.old_pos = self.last_position
		self.slide_frames = SLIDE_FRAMES

	def on_death(self, evt):
		# On death, make a copy of self, add it to the list of effects, and trigger its on damaged
		if evt.damage_event:
			s = copy(self)
			s.x = self.unit.x
			s.y = self.unit.y
			s.is_death_flash = True

			if not self.unit.is_player_controlled and not self.unit.name == "Mordred":
				get_main_view().queue_effect(s)
			else:
				# Clear all effects on the square except last death
				get_main_view().effects = [e for e in get_main_view().effects if not ((e.x == self.unit.x) and (e.y == self.unit.y))]
				get_main_view().effects.append(s)

		if self.unit.is_player_controlled:
			# Streak back to 0
			SteamAdapter.set_stat('s', 0)
			# 1 more loss
			losses = SteamAdapter.get_stat('l')
			SteamAdapter.set_stat('l', losses + 1)
			get_main_view().play_music('lose_theme')
			get_main_view().play_sound("death_player")

		else:
			if self.unit.is_boss:
				get_main_view().play_sound("death_boss")
			else:
				get_main_view().play_sound("death_enemy")

		SteamAdapter.record_kill(self.unit.name)
		if hasattr(get_main_view(), 'game') and get_main_view().game and not self.unit.is_player_controlled:
			get_main_view().game.session_kills += 1
		SteamAdapter.unlock_bestiary(self.unit.name)
		if self.unit.parent:
			SteamAdapter.unlock_bestiary(self.unit.parent.name)
		

	def on_item(self, evt):
		get_main_view().play_sound("item_pickup")

	def draw(self, surface, no_pos=False):
		self.advance()

		if not no_pos:
			x = SPRITE_SIZE * (self.unit.x-self.unit.radius)
			y = SPRITE_SIZE * (self.unit.y-self.unit.radius)
		elif no_pos:

			x_offset_cells = 4 - (2*self.unit.radius)
			x = x_offset_cells * SPRITE_SIZE
			y = 0

		if self.hit_flash_colors and self.hit_flash_sub_frame < HIT_FLASH_SUBFRAMES:
			flash_image = self.sheet.get_glow_frame(self.anim, self.anim_frame, self.hit_flash_colors[0], self.unit.sprite.face_left)
			surface.blit(flash_image, (x, y))
		elif not self.unit.killed:
			frame_dict = self.sheet.anim_frames_flipped if self.unit.sprite.face_left else self.sheet.anim_frames

			frame = frame_dict[self.anim]
			if self.anim_frame >= len(frame):
				assert False, "Trying to render frame %d of anim %d on %s, impossible" % (self.anim_frame, self.anim, self.unit.name)
			to_draw = frame[self.anim_frame]
			surface.blit(to_draw, (x, y))
		
		if self.unit.outline_color:
			glow_image = self.sheet.get_glow_frame(self.anim, self.anim_frame, self.unit.outline_color, self.unit.sprite.face_left, outline=True)
			surface.blit(glow_image, (x-1, y-1))
			
		if self.hit_flash_colors:
			self.hit_flash_sub_frame += 1
			if self.hit_flash_sub_frame >= HIT_FLASH_SUBFRAMES * 2:
				self.hit_flashes_shown += 1
				self.hit_flash_sub_frame = 0
				if self.hit_flashes_shown == HIT_FLASH_FLASHES:
					self.hit_flash_colors = self.hit_flash_colors[1:]
					self.hit_flashes_shown = 0
					if not self.hit_flash_colors:
						self.finished = self.is_death_flash

	def is_idle(self):
		#if self.slide_frames:
		#   return False
		if self.anim == ANIM_ATTACK:
			return self.anim_frame >= ATTACK_FINISHED_FRAME
		else:
			return self.anim == ANIM_IDLE

class SimpleSprite(object):

	def __init__(self, x, y, image, speed=1, loop=False, sync=False):
		self.image = image
		self.speed = speed
		self.x = x
		self.y = y
		self.loop = loop

		self.finished = False
		self.frame = 0
		self.subframe = 0
		self.sync = sync

	def draw(self, surface):
		self.advance()

		x = SPRITE_SIZE * self.x
		y = SPRITE_SIZE * self.y
		sourcerect = (SPRITE_SIZE * self.frame, 0, SPRITE_SIZE, SPRITE_SIZE)
		surface.blit(self.image, (x, y), sourcerect)

	def advance(self):
		if self.sync:
			if UIConstants.idle_subframe == 0:
				self.frame += 1

		else:
			self.subframe += 1

			if self.subframe == self.speed:
				self.subframe = 0
				self.frame += 1

		if self.frame >= (self.image.get_width() // SPRITE_SIZE):
			if not self.loop:
				self.finished = True
			else:
				self.frame = 0
				self.subframe = 0


class EffectRect(object):

	def __init__(self, x, y, color, frames):
		self.color = color
		self.total_frames = frames
		self.finished = False
		self.frame = 0

		self.x = x
		self.y = y

	def draw(self, surface):
		x = SPRITE_SIZE * self.x
		y = SPRITE_SIZE * self.y
		rect = (x, y, SPRITE_SIZE, SPRITE_SIZE)
		t = (self.total_frames - self.frame) / float(self.total_frames)
		color = tween_color(self.color, Color(0, 0, 0), t)
		pygame.draw.rect(surface, color.to_tup(), rect)
		self.advance()

	def advance(self):
		self.frame += 1
		if self.frame == self.total_frames:
			self.finished = True

class Star(object):

	def __init__(self, image):
		self.orig_image = image
		self.image = image.copy()
		self.frame = 0
		self.lifetime = 1200

	def advance(self):
		self.frame += 1
		high_point = self.lifetime // 2
		intensity = (high_point - abs(self.frame - high_point)) / high_point
		intensity = math.pow(intensity, 2)
		v = math.ceil(255 * intensity)


		self.image.blit(self.orig_image, (0, 0))
		self.image.fill((v, v, v), special_flags=pygame.BLEND_RGB_MULT)

	def is_finished(self):
		return self.frame >= self.lifetime

KEY_BIND_UP = 0
KEY_BIND_DOWN = 1
KEY_BIND_LEFT = 2
KEY_BIND_RIGHT = 3
KEY_BIND_UP_RIGHT = 4
KEY_BIND_UP_LEFT = 5
KEY_BIND_DOWN_RIGHT = 6
KEY_BIND_DOWN_LEFT = 7
KEY_BIND_PASS = 8
KEY_BIND_CONFIRM = 9
KEY_BIND_ABORT = 10
KEY_BIND_SPELL_1 = 11
KEY_BIND_SPELL_2 = 12
KEY_BIND_SPELL_3 = 13
KEY_BIND_SPELL_4 = 14
KEY_BIND_SPELL_5 = 15
KEY_BIND_SPELL_6 = 16
KEY_BIND_SPELL_7 = 17
KEY_BIND_SPELL_8 = 18
KEY_BIND_SPELL_9 = 19
KEY_BIND_SPELL_10 = 20
KEY_BIND_MODIFIER_1 = 21
KEY_BIND_MODIFIER_2 = 22
KEY_BIND_TAB = 23
KEY_BIND_VIEW = 25
KEY_BIND_WALK = 26
KEY_BIND_AUTOPICKUP = 27
KEY_BIND_CHAR = 28
KEY_BIND_SPELLS = 29
KEY_BIND_SKILLS = 30
KEY_BIND_HELP = 31
KEY_BIND_INTERACT = 32
KEY_BIND_MESSAGE_LOG = 33
KEY_BIND_THREAT = 34
KEY_BIND_LOS = 35
KEY_BIND_NEXT_EXAMINE_TARGET = 36
KEY_BIND_PREV_EXAMINE_TARGET = 37
KEY_BIND_FF = 38
KEY_BIND_REROLL = 39
KEY_BIND_MAX = KEY_BIND_REROLL

KEY_BIND_OPTION_ACCEPT = KEY_BIND_MAX + 1
KEY_BIND_OPTION_ABORT = KEY_BIND_MAX + 2
KEY_BIND_OPTION_RESET = KEY_BIND_MAX + 3


default_key_binds = {   
	KEY_BIND_UP : [pygame.K_UP, pygame.K_KP8],
	KEY_BIND_DOWN : [pygame.K_DOWN, pygame.K_KP2],
	KEY_BIND_LEFT : [pygame.K_LEFT, pygame.K_KP4],
	KEY_BIND_RIGHT : [pygame.K_RIGHT, pygame.K_KP6],
	KEY_BIND_UP_RIGHT : [pygame.K_KP9, None],
	KEY_BIND_UP_LEFT: [pygame.K_KP7, None],
	KEY_BIND_DOWN_RIGHT: [pygame.K_KP3, None],
	KEY_BIND_DOWN_LEFT: [pygame.K_KP1, None],
	KEY_BIND_PASS : [pygame.K_SPACE, pygame.K_KP5],
	KEY_BIND_CONFIRM : [pygame.K_RETURN, pygame.K_KP_ENTER],
	KEY_BIND_ABORT : [pygame.K_ESCAPE, None],
	KEY_BIND_SPELL_1 : [pygame.K_1, None],
	KEY_BIND_SPELL_2 : [pygame.K_2, None],
	KEY_BIND_SPELL_3 : [pygame.K_3, None], 
	KEY_BIND_SPELL_4 : [pygame.K_4, None], 
	KEY_BIND_SPELL_5 : [pygame.K_5, None], 
	KEY_BIND_SPELL_6 : [pygame.K_6, None], 
	KEY_BIND_SPELL_7 : [pygame.K_7, None], 
	KEY_BIND_SPELL_8 : [pygame.K_8, None], 
	KEY_BIND_SPELL_9 : [pygame.K_9, None], 
	KEY_BIND_SPELL_10 : [pygame.K_0, None], 
	KEY_BIND_MODIFIER_1 : [pygame.K_LSHIFT, pygame.K_RSHIFT], 
	KEY_BIND_MODIFIER_2 : [pygame.K_LALT, pygame.K_RALT],
	KEY_BIND_TAB : [pygame.K_TAB, None], 
	KEY_BIND_VIEW : [pygame.K_v, None], 
	KEY_BIND_WALK : [pygame.K_w, None], 
	KEY_BIND_AUTOPICKUP : [pygame.K_a, None], 
	KEY_BIND_CHAR : [pygame.K_c, pygame.K_BACKQUOTE], 
	KEY_BIND_SPELLS : [pygame.K_s, None], 
	KEY_BIND_SKILLS : [pygame.K_k, None], 
	KEY_BIND_HELP : [pygame.K_h, pygame.K_SLASH],
	KEY_BIND_INTERACT : [pygame.K_i, pygame.K_PERIOD],
	KEY_BIND_MESSAGE_LOG : [pygame.K_m, None],
	KEY_BIND_THREAT: [pygame.K_t, None],
	KEY_BIND_LOS: [pygame.K_l, None],
	KEY_BIND_PREV_EXAMINE_TARGET: [pygame.K_PAGEUP, None],
	KEY_BIND_NEXT_EXAMINE_TARGET: [pygame.K_PAGEDOWN, None],
	KEY_BIND_FF: [pygame.K_BACKSPACE, None],
	KEY_BIND_REROLL: [pygame.K_r, None]
}

key_names = {
	KEY_BIND_UP : "up",
	KEY_BIND_DOWN : "down",
	KEY_BIND_LEFT : "left",
	KEY_BIND_RIGHT : "right",
	KEY_BIND_UP_RIGHT : "up-right",
	KEY_BIND_UP_LEFT: "up-left",
	KEY_BIND_DOWN_RIGHT: "down-right",
	KEY_BIND_DOWN_LEFT: "down-left",
	KEY_BIND_PASS : "pass/channel",
	KEY_BIND_CONFIRM : "confirm/cast",
	KEY_BIND_ABORT : "abort/cast",
	KEY_BIND_SPELL_1 : "Spell 1",
	KEY_BIND_SPELL_2 : "Spell 2",
	KEY_BIND_SPELL_3 : "Spell 3",
	KEY_BIND_SPELL_4 : "Spell 4",
	KEY_BIND_SPELL_5 : "Spell 5",
	KEY_BIND_SPELL_6 : "Spell 6",
	KEY_BIND_SPELL_7 : "Spell 7",
	KEY_BIND_SPELL_8 : "Spell 8",
	KEY_BIND_SPELL_9 : "Spell 9",
	KEY_BIND_SPELL_10 : "Spell 10",
	KEY_BIND_MODIFIER_1 : "Spell Modifier Key",
	KEY_BIND_MODIFIER_2 : "Item Modifier Key",
	KEY_BIND_TAB : "Next Target",
	KEY_BIND_VIEW : "Look",
	KEY_BIND_WALK : "Walk",
	KEY_BIND_AUTOPICKUP : "Autopickup",
	KEY_BIND_CHAR : "Character Sheet",
	KEY_BIND_SPELLS : "Spells",
	KEY_BIND_SKILLS : "Skills",
	KEY_BIND_HELP : "Help",
	KEY_BIND_INTERACT : "Interact",
	KEY_BIND_MESSAGE_LOG : "Message Log",
	KEY_BIND_THREAT : "Show Threat Zone",
	KEY_BIND_LOS : "Show Line of Sight",
	KEY_BIND_PREV_EXAMINE_TARGET : "Next tooltip",
	KEY_BIND_NEXT_EXAMINE_TARGET : "Prev tooltip",
	KEY_BIND_FF: "Fast Forward",
	KEY_BIND_REROLL: "Reroll Rifts"
}

