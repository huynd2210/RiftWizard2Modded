"""
Extract rendering utilities from RiftWizard2.py into view modules.
Creates:
  - src/view/rendering/image_utils.py (get_image, recolor, pixel_is_empty, get_glow, asset helpers)
  - src/view/rendering/sprite.py (SpriteSheet, UnitSprite, SimpleSprite, EffectRect, Star)
  - src/view/rendering/visual_effects.py (LeapEffect, ProjectileEffect)
  
RiftWizard2.py keeps everything via `from <module> import *`.
"""

with open('RiftWizard2.py', 'r', encoding='utf-8') as f:
    content = f.read()

# ============================================================
# 1. Create image_utils.py (lines 348-486)
# ============================================================
image_utils_content = '''"""Image loading, caching, recoloring, and glow utilities."""
import os
import pygame
from Game import *

image_cache = {}

def get_image(asset, fill_color=None, alphafy=False, recolor_primary=None, recolor_secondary=None):
\tassert(asset)
\tassert(isinstance(asset, list))
\tassert(isinstance(asset[0], str))

\t# First check 
\tpath = os.path.join('rl_data', *asset) + '.png'
\tkey = (path, fill_color, alphafy, recolor_primary, recolor_secondary)
\tif key in image_cache:
\t\treturn image_cache[key]

\t# If the path cannot be resolved in the main data directory, try treating it as a mod path
\tif not os.path.exists(path):
\t\tmod_path = os.path.join('mods', *asset) + '.png'
\t\tif os.path.exists(mod_path):
\t\t\tpath = mod_path
\t\t
\tif not os.path.exists(path):
\t\t# Todo- cache None?
\t\treturn None

\timage = pygame.image.load(path)

\tif alphafy:
\t\timage.set_colorkey((0, 0, 0))

\tif fill_color:
\t\timage.fill(fill_color, special_flags=pygame.BLEND_RGBA_MIN)
\t\timage_cache[(path, fill_color)] = image

\tif recolor_primary:
\t\tdo_recolor_primary(image, recolor_primary.to_tup())

\tif recolor_secondary:
\t\tdo_recolor_secondary(image, recolor_secondary.to_tup())

\timage_cache[key] = image

\treturn image_cache[key]

def do_recolor_primary(image, new_color):
\treturn recolor_nth_color(image, new_color, n=0)

def do_recolor_secondary(image, new_color):
\treturn recolor_nth_color(image, new_color, n=1)

def recolor_nth_color(image, new_color, n):
\tcolor_counts = {}
\tfor i in range(image.get_width()):
\t\tfor j in range(image.get_height()):
\t\t\tcur_color = image.get_at((i, j))
\t\t\tif cur_color.a == 0:
\t\t\t\tcontinue
\t\t\tif cur_color.r == cur_color.g == cur_color.b == 0:
\t\t\t\tcontinue
\t\t\tif not tuple(cur_color) in color_counts:
\t\t\t\tcolor_counts[tuple(cur_color)] = 0
\t\t\tcolor_counts[tuple(cur_color)] += 1

\tcolors = [color for color, freq in sorted(color_counts.items(), key=lambda t: t[1], reverse=True)]
\t# If n > number of colors, return original image

\tif n > len(colors):
\t\treturn image

\tnth_color = colors[n]

\tfor i in range(image.get_width()):
\t\tfor j in range(image.get_height()):
\t\t\tcur_color = image.get_at((i, j))
\t\t\tif cur_color == nth_color:
\t\t\t\timage.set_at((i, j), new_color)

\treturn image

def get_spell_asset(spell):
\tif spell.asset:
\t\tasset = spell.asset
\telif isinstance(spell, Item):
\t\tasset = ['tiles', 'items', 'animated', spell.name.lower().replace(' ', '_')]
\telse:
\t\tasset = ['UI', 'spell skill icons', spell.name.lower().replace(' ', '_')]
\treturn asset

def get_unit_asset(unit):

\tif unit.asset:
\t\treturn unit.asset

\tname = unit.get_asset_name()

\tif "skeletal" in name:
\t
\t\tif unit.stationary:
\t\t\tname = "skeletal_stationary"
\t\telif unit.flying:
\t\t\tname = 'skeletal_flying' 
\t\telse:
\t\t\tname = "skeletal"

\tif unit.is_lair:
\t\tname = "lair"

\treturn ['char', name]

def pixel_is_empty(p):
\tif p.a == 0:
\t\treturn True
\tif p.r == p.g == p.b == 0:
\t\treturn True
\treturn False

def get_glow(surface, color, outline=False, radius=0):

\tfrom RiftWizard2 import SPRITE_SIZE
\tframe_size = SPRITE_SIZE + (2*radius*SPRITE_SIZE)
\tglow_frame = pygame.Surface((frame_size+2, frame_size+2), flags=pygame.SRCALPHA)

\tfor i in range(0, frame_size):
\t\tfor j in range(0, frame_size):
\t\t\tc = surface.get_at((i, j))
\t\t\t
\t\t\tif pixel_is_empty(c):
\t\t\t\tcontinue

\t\t\tif outline:
\t\t\t\tfor src_p in [(i-1, j), (i+1, j), (i, j-1), (i, j+1)]:
\t\t\t\t\tdst_p = (src_p[0] + 1, src_p[1] + 1)

\t\t\t\t\t# Out of bounds of original sprite- consider empty, colorize
\t\t\t\t\tif src_p[0] < 0 or src_p[0] >= surface.get_width() or src_p[1] < 0 or src_p[1] >= surface.get_height():
\t\t\t\t\t\tglow_frame.set_at(dst_p, color.to_tup())

\t\t\t\t\t# In bounds- colorize if empty
\t\t\t\t\telif pixel_is_empty(surface.get_at(src_p)):
\t\t\t\t\t\tglow_frame.set_at(dst_p, color.to_tup())
\t\t\telse:
\t\t\t\tglow_frame.set_at((i, j), color.to_tup())

\treturn glow_frame
'''

with open('src/view/rendering/image_utils.py', 'w', encoding='utf-8') as f:
    f.write(image_utils_content)
print("Created src/view/rendering/image_utils.py")

# ============================================================
# 2. Create sprite.py (SpriteSheet, UnitSprite, SimpleSprite, EffectRect, Star)
# These classes reference: pygame, SPRITE_SIZE, ANIM_*, SUB_FRAMES, main_view,
#   image_cache, get_image, get_glow, Color, tween_color, ChannelBuff, etc.
# ============================================================

# Read lines 530-1013 from the original file for these classes
with open('RiftWizard2.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

sprite_classes = lines[526:1013]  # lines 527-1013 (0-indexed: 526..1012)

sprite_content = '''"""Sprite rendering: SpriteSheet, UnitSprite, SimpleSprite, EffectRect, Star."""
import pygame
import math
from Game import *
from image_utils import get_image, get_glow, pixel_is_empty
import RiftWizard2

# Re-import constants from RiftWizard2 at module level
# These will be set up when RiftWizard2 finishes loading
def _get_constants():
\t"""Lazy-load constants from RiftWizard2 to avoid circular imports."""
\treturn (
\t\tRiftWizard2.SPRITE_SIZE,
\t\tRiftWizard2.ANIM_FLINCH,
\t\tRiftWizard2.ANIM_ATTACK,
\t\tRiftWizard2.ANIM_IDLE,
\t\tRiftWizard2.SUB_FRAMES,
\t\tRiftWizard2.ATTACK_FINISHED_FRAME,
\t\tRiftWizard2.main_view,
\t)

'''

sprite_content += ''.join(sprite_classes)

with open('src/view/rendering/sprite.py', 'w', encoding='utf-8') as f:
    f.write(sprite_content)
print("Created src/view/rendering/sprite.py")

# ============================================================
# 3. Create visual_effects.py (LeapEffect, ProjectileEffect)
# ============================================================

visual_effects_lines = lines[654:718]  # lines 655-718 (0-indexed)

visual_effects_content = '''"""Visual effects: LeapEffect, ProjectileEffect."""
import pygame
from Game import *

'''

visual_effects_content += ''.join(visual_effects_lines)

with open('src/view/rendering/visual_effects.py', 'w', encoding='utf-8') as f:
    f.write(visual_effects_content)
print("Created src/view/rendering/visual_effects.py")

# ============================================================
# 4. Add imports to RiftWizard2.py and replace extracted code with comments
# ============================================================

# Add view module imports after the existing imports section
import_marker = "import SteamAdapter\n"
view_imports = """from src.view.rendering.image_utils import *
from src.view.rendering.visual_effects import *
"""

content = content.replace(import_marker, import_marker + view_imports)

# Replace image utility functions with comment
content = content.replace(
    '''def get_image(asset, fill_color=None, alphafy=False, recolor_primary=None, recolor_secondary=None):
\tassert(asset)
\tassert(isinstance(asset, list))
\tassert(isinstance(asset[0], str))

\t# First check 
\tpath = os.path.join('rl_data', *asset) + '.png'
\tkey = (path, fill_color, alphafy, recolor_primary, recolor_secondary)
\tif key in image_cache:
\t\treturn image_cache[key]

\t# If the path cannot be resolved in the main data directory, try treating it as a mod path
\tif not os.path.exists(path):
\t\tmod_path = os.path.join('mods', *asset) + '.png'
\t\tif os.path.exists(mod_path):
\t\t\tpath = mod_path
\t\t
\tif not os.path.exists(path):
\t\t# Todo- cache None?
\t\treturn None

\timage = pygame.image.load(path)

\tif alphafy:
\t\timage.set_colorkey((0, 0, 0))

\tif fill_color:
\t\timage.fill(fill_color, special_flags=pygame.BLEND_RGBA_MIN)
\t\timage_cache[(path, fill_color)] = image

\tif recolor_primary:
\t\tdo_recolor_primary(image, recolor_primary.to_tup())

\tif recolor_secondary:
\t\tdo_recolor_secondary(image, recolor_secondary.to_tup())

\timage_cache[key] = image

\treturn image_cache[key]

def do_recolor_primary(image, new_color):
\treturn recolor_nth_color(image, new_color, n=0)

def do_recolor_secondary(image, new_color):
\treturn recolor_nth_color(image, new_color, n=1)

def recolor_nth_color(image, new_color, n):
\tcolor_counts = {}
\tfor i in range(image.get_width()):
\t\tfor j in range(image.get_height()):
\t\t\tcur_color = image.get_at((i, j))
\t\t\tif cur_color.a == 0:
\t\t\t\tcontinue
\t\t\tif cur_color.r == cur_color.g == cur_color.b == 0:
\t\t\t\tcontinue
\t\t\tif not tuple(cur_color) in color_counts:
\t\t\t\tcolor_counts[tuple(cur_color)] = 0
\t\t\tcolor_counts[tuple(cur_color)] += 1

\tcolors = [color for color, freq in sorted(color_counts.items(), key=lambda t: t[1], reverse=True)]
\t# If n > number of colors, return original image

\tif n > len(colors):
\t\treturn image

\tnth_color = colors[n]

\tfor i in range(image.get_width()):
\t\tfor j in range(image.get_height()):
\t\t\tcur_color = image.get_at((i, j))
\t\t\tif cur_color == nth_color:
\t\t\t\timage.set_at((i, j), new_color)

\treturn image

def get_spell_asset(spell):
\tif spell.asset:
\t\tasset = spell.asset
\telif isinstance(spell, Item):
\t\tasset = ['tiles', 'items', 'animated', spell.name.lower().replace(' ', '_')]
\telse:
\t\tasset = ['UI', 'spell skill icons', spell.name.lower().replace(' ', '_')]
\treturn asset

def get_unit_asset(unit):

\tif unit.asset:
\t\treturn unit.asset

\tname = unit.get_asset_name()

\tif "skeletal" in name:
\t
\t\tif unit.stationary:
\t\t\tname = "skeletal_stationary"
\t\telif unit.flying:
\t\t\tname = 'skeletal_flying' 
\t\telse:
\t\t\tname = "skeletal"

\tif unit.is_lair:
\t\tname = "lair"

\treturn ['char', name]

def pixel_is_empty(p):
\tif p.a == 0:
\t\treturn True
\tif p.r == p.g == p.b == 0:
\t\treturn True
\treturn False

def get_glow(surface, color, outline=False, radius=0):

\tframe_size = SPRITE_SIZE + (2*radius*SPRITE_SIZE)
\tglow_frame = pygame.Surface((frame_size+2, frame_size+2), flags=pygame.SRCALPHA)

\tfor i in range(0, frame_size):
\t\tfor j in range(0, frame_size):
\t\t\tc = surface.get_at((i, j))
\t\t\t
\t\t\tif pixel_is_empty(c):
\t\t\t\tcontinue

\t\t\tif outline:
\t\t\t\tfor src_p in [(i-1, j), (i+1, j), (i, j-1), (i, j+1)]:
\t\t\t\t\tdst_p = (src_p[0] + 1, src_p[1] + 1)

\t\t\t\t\t# Out of bounds of original sprite- consider empty, colorize
\t\t\t\t\tif src_p[0] < 0 or src_p[0] >= surface.get_width() or src_p[1] < 0 or src_p[1] >= surface.get_height():
\t\t\t\t\t\tglow_frame.set_at(dst_p, color.to_tup())

\t\t\t\t\t# In bounds- colorize if empty
\t\t\t\t\telif pixel_is_empty(surface.get_at(src_p)):
\t\t\t\t\t\tglow_frame.set_at(dst_p, color.to_tup())
\t\t\telse:
\t\t\t\tglow_frame.set_at((i, j), color.to_tup())

\treturn glow_frame''',
    '# Image utilities moved to src/view/rendering/image_utils.py'
)

with open('RiftWizard2.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("Modified RiftWizard2.py - replaced image utilities with import")
print("Done!")
