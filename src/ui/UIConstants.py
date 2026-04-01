import sys
import pygame
import text
import os

COLOR_LAIR_PRIMARY = (255, 0, 0, 255)
COLOR_LAIR_SECONDARY = (0, 255, 0, 255)

from Level import *
from Color import *
from Item import *
from LevelGen import set_level_size

STATUS_ICON_SIZE = 3
SPRITE_SIZE = 16

ANIM_FLINCH = 0
ANIM_ATTACK = 1
ANIM_IDLE = 2

SUB_FRAMES = [
	12,
	12,
	6
]

HIT_FLASH_FLASHES = 3
HIT_FLASH_SUBFRAMES = 2

STATUS_SUBFRAMES = 12

SOUND_COOLDOWN_MAX = 2

CHAR_HEART = 'HP'#chr(3)
CHAR_SHIELD = 'SH' #chr(4)
CHAR_CLARITY = 'CL'

BORDER_COLOR = (100, 100, 100)

COLOR_CLARITY = (2, 136, 209)

HIGHLIGHT_COLOR = (127, 127, 127)

ATTACK_FINISHED_FRAME = 3 

SLIDE_FRAMES = 0

STATE_LEVEL = 0
STATE_CHAR_SHEET = 1
STATE_SHOP = 2
STATE_TITLE = 3
STATE_OPTIONS = 4
STATE_MESSAGE = 5
STATE_CONFIRM = 6
STATE_REMINISCE = 7
STATE_REBIND = 8
STATE_COMBAT_LOG = 9
STATE_PICK_MODE = 10
STATE_PICK_TRIAL = 11
STATE_SETUP_CUSTOM = 12
STATE_RUN_HISTORY = 13

SHOP_TYPE_SPELLS = 0
SHOP_TYPE_UPGRADES = 1
SHOP_TYPE_SPELL_UPGRADES = 2
SHOP_TYPE_SHOP = 3
SHOP_TYPE_BESTIARY = 4

CHAR_SHEET_SELECT_TYPE_SPELLS = 0
CHAR_SHEET_SELECT_TYPE_SKILLS = 1

MAX_PATH_DELAY = 1

STAR_SPAWN_CHANCE = 0.0001

# Default vals, should get overriden later
RENDER_WIDTH = 1920
RENDER_HEIGHT = 1080
LEVEL_SIZE = 33

SIZE_SMALL = 1
SIZE_MED = 2
SIZE_LARGE = 3

idle_frame = 0
idle_subframe = 0
cloud_frame_clock = 0
main_view = None

def set_size(new_size):
	global SIZE
	global RENDER_WIDTH
	global RENDER_HEIGHT
	global LEVEL_SIZE

	if new_size == SIZE_LARGE:
		RENDER_WIDTH = 1920
		RENDER_HEIGHT = 1080
		LEVEL_SIZE = 33
		set_level_size(33)
		SIZE = SIZE_LARGE

	if new_size == SIZE_MED:
		RENDER_WIDTH = 1600
		RENDER_HEIGHT = 900
		LEVEL_SIZE = 28
		set_level_size(28)
		SIZE = SIZE_MED

	if new_size == SIZE_SMALL:
		RENDER_WIDTH = 1366
		RENDER_HEIGHT = 768
		LEVEL_SIZE = 24
		set_level_size(24)
		SIZE = SIZE_SMALL

SIZE = SIZE_SMALL if 'size_small' in sys.argv else SIZE_MED if 'size_med' in sys.argv else SIZE_LARGE
set_size(SIZE)

SPELL_FAIL_LOCKOUT_FRAMES = 12

COLOR_VICTORY = Tags.Ice.color.to_tup()

# How many squares per frame are flipped from one level to the next during deploy/undeploy
DEPLOY_SPEED = 4

# Attempt to fix high DPI for windows
try:
	import ctypes
	errorCode = ctypes.windll.shcore.SetProcessDpiAwareness(2)
except:
	pass

# Hack to fix highlight bug
class SpellCharacterWrapper(object):
	def __init__(self, spell):
		self.spell = spell

	def __eq__(self, other):
		if not isinstance(other, SpellCharacterWrapper):
			return False
		return self.spell == other.spell

class TooltipExamineTarget(object):

	def __init__(self, desc):
		self.description = desc

LEARN_SPELL_TARGET = TooltipExamineTarget("Learn a new spell")
LEARN_SKILL_TARGET = TooltipExamineTarget("Learn a new skill")
CHAR_SHEET_TARGET = TooltipExamineTarget("Learn new spells and abilities")
INSTRUCTIONS_TARGET = TooltipExamineTarget("Learn how to play")
OPTIONS_TARGET = TooltipExamineTarget("Adjust options")
STUNNED_TARGET = TooltipExamineTarget("You cannot move or cast this turn.\nYou must pass the turn.\n(Click on yourself or press numpad 5).")
REROLL_PORTALS_TARGET = TooltipExamineTarget("Reroll the destinations of all rifts.  Limit one use per level.")

WELCOME_TARGET = TooltipExamineTarget(text.welcome_text)
DEPLOY_TARGET = TooltipExamineTarget(text.deploy_text)

UNPURCHASED_TARGET = TooltipExamineTarget("Only show options that you have never purchased.")
UNVICTORIED_TARGET = TooltipExamineTarget("Only show options that you have never gotten a victory with.")

TOOLTIP_PREV = 0
TOOLTIP_NEXT = 1
TOOLTIP_EXIT = 2
TOOLTIP_UPGRADE = 3

UI_TOP = 0
UI_LEFT = 1
UI_RIGHT = 2
UI_BOTTOM = 3
UI_UPPER_LEFT = 4
UI_UPPER_RIGHT = 5
UI_LOWER_LEFT = 6
UI_LOWER_RIGHT = 7
UI_FIRST = 0
UI_LAST = UI_LOWER_RIGHT

TITLE_SELECTION_LOAD = 0
TITLE_SELECTION_ABANDON = 1
TITLE_SELECTION_NEW = 2
TITLE_SELECTION_OPTIONS = 3
TITLE_SELECTION_BESTIARY = 4
TITLE_SELECTION_HISTORY = 5
TITLE_SELECTION_DISCORD = 6
TITLE_SELECTION_MOD = 7
TITLE_SELECTION_ARENA = 8
TITLE_SELECTION_EXIT = 9
TITLE_SELECTION_MAX = TITLE_SELECTION_EXIT

OPTION_HELP = 0
OPTION_SOUND_VOLUME = 1
OPTION_MUSIC_VOLUME = 2
OPTION_SPELL_SPEED = 3
OPTION_DISPLAY_MODE = 4
OPTION_CONTROLS = 5
OPTION_RETURN = 6
OPTION_EXIT = 7
OPTION_MAX = OPTION_EXIT
OPTION_SMART_TARGET = 8

GAME_MODE_NORMAL = 0
GAME_MODE_TRIALS = 1
GAME_MODE_WEEKLY = 2
GAME_MODE_RANDOM = 3
GAME_MODE_CUSTOM = 4
GAME_MODE_MAX = GAME_MODE_RANDOM

COLOR_XP = (229, 191, 0)

tooltip_colors = {}
for tag in Tags:
	tooltip_colors[tag.name.lower()] = tag.color
tooltip_colors.update(attr_colors)
tooltip_colors['petrify'] = Tags.Construct.color
tooltip_colors['petrified'] = tooltip_colors['petrify']
tooltip_colors['petrifies'] = tooltip_colors['petrify']
tooltip_colors['frozen'] = Tags.Ice.color
tooltip_colors['freezes'] = Tags.Ice.color
tooltip_colors['freeze'] = Tags.Ice.color
tooltip_colors['stunned'] = Tags.Physical.color
tooltip_colors['stun'] = tooltip_colors['stunned']
tooltip_colors['stuns'] = tooltip_colors['stunned']
tooltip_colors['berserk'] = COLOR_DAMAGE
tooltip_colors['poisoned'] = Tags.Poison.color
tooltip_colors['blind'] = Tags.Holy.color
tooltip_colors['blinded'] = tooltip_colors['blind']
tooltip_colors['glassify'] = Tags.Glass.color
tooltip_colors['glassified'] = Tags.Glass.color
tooltip_colors['quick_cast'] = Color(255, 255, 255)
tooltip_colors['wizard'] = Color(2, 136, 209)
tooltip_colors['enemy'] = tooltip_colors['damage']
tooltip_colors['ally'] = Tags.Conjuration.color
tooltip_colors['hp_cost'] = Tags.Blood.color
tooltip_colors['charge'] = COLOR_CHARGES
tooltip_colors['charges'] = COLOR_CHARGES

tooltip_colors['radiance'] = Tags.Holy.color
tooltip_colors['chromatic sigil'] = Tags.Arcane.color
tooltip_colors['blade dance'] = Tags.Physical.color
tooltip_colors['ethereal chains'] = Tags.Arcane.color
tooltip_colors['mark of death'] = Tags.Dark.color

tt_attrs = [
	'damage',
	'minion_health',
	'minion_damage',
	'breath_damage',
	'minion_duration',
	'minion_range',
	'duration',
	'radius',
	'num_summons',
	'num_targets',
	'shields',
	'shot_cooldown',
	'strikechance',
	'cooldown',
	'cascade_range',
]

REPEAT_INTERVAL = .05
REPEAT_DELAY = .2

MUSIC_OVER_EVENT = pygame.USEREVENT + 1
from collections import namedtuple

tag_keys = {
	'f': Tags.Fire,
	'i': Tags.Ice,
	'l': Tags.Lightning,
	'n': Tags.Nature,
	'a': Tags.Arcane,
	'd': Tags.Dark,
	'h': Tags.Holy,
	'm': Tags.Metallic,
	'b': Tags.Blood,

	's': Tags.Sorcery,
	'e': Tags.Enchantment,
	'c': Tags.Conjuration,

	'y': Tags.Eye,
	'r': Tags.Dragon,
	'o': Tags.Orb,
	'k': Tags.Chaos,
	'w': Tags.Word,
	't': Tags.Translocation,
	'p': Tags.Physical,
	'x': Tags.Poison
}

filter_attrs = [
	'damage',
	'radius',
	'duration',
	'num_targets',
	'num_summons',
	'minion_health',
	'minion_damage',
	'minion_duration',
	'minion_range',
]

attr_keys = {
		'd': 'damage',
		'r': 'radius',
		'u': 'duration',
		't': 'num_targets',
		's': 'num_summons',
		'h': 'minion_health',
		'a': 'minion_damage',
		'i': 'minion_duration',
		'n': 'minion_range',
}
