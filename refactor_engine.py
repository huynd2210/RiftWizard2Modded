"""
Carefully extract independent classes from Level.py into separate modules.
Level.py becomes a facade that re-exports everything.

Only truly independent classes/functions are extracted:
- Geometry.py: Point, distance, dot_product, get_min_angle, get_cast_point
- Color.py: Color, tween, tween_color, random_color, color constants
- Event.py: Event namedtuples, EventHandler
- Effect.py: Effect, Cloud (depends on Color)
"""
import re

with open('src/engine/Level.py', 'r', encoding='utf-8') as f:
    original = f.read()
    lines = original.split('\n')

# Helper: extract line range (1-indexed, inclusive) and return both the text and the remaining lines
def extract_lines(all_lines, ranges):
    """Extract specified line ranges and return (extracted_text, remaining_lines)"""
    extracted = []
    remove_indices = set()
    for start, end in ranges:
        for i in range(start - 1, end):  # convert to 0-indexed
            extracted.append(all_lines[i])
            remove_indices.add(i)
    remaining = [line for i, line in enumerate(all_lines) if i not in remove_indices]
    return '\n'.join(extracted), remaining

# ============================================================
# 1. Create Geometry.py (lines 12, 59-65, 104-136)
# ============================================================
geometry_content = '''import math
from collections import namedtuple

Point = namedtuple("Point", "x y")

def distance(p1, p2, diag=False, euclidean=True):
\tif diag:
\t\treturn max(abs(p1.x - p2.x), abs(p1.y - p2.y))
\tif euclidean:
\t\treturn math.sqrt(math.pow((p1.x - p2.x), 2) + math.pow((p1.y - p2.y), 2))
\t
\treturn abs(p1.x - p2.x) + abs(p1.y - p2.y)

def dot_product(x1, y1, x2, y2):
\treturn x1 * x2 + y1 * y2

# Returns the minimum angle between the lines AB and AC
def get_min_angle(A_x, A_y, B_x, B_y, C_x, C_y):
\tAB_x = B_x - A_x
\tAB_y = B_y - A_y
\tAC_x = C_x - A_x
\tAC_y = C_y - A_y

\tlen_AB = math.sqrt(dot_product(AB_x, AB_y, AB_x, AB_y))
\tlen_AC = math.sqrt(dot_product(AC_x, AC_y, AC_x, AC_y))

\t# return 0 if 2 of the points are the same
\tif len_AB == 0 or len_AC == 0:
\t\treturn 0

\tcos_theta = dot_product(AB_x, AB_y, AC_x, AC_y) / (len_AB * len_AC)
\tcos_theta = min(1.0, cos_theta)
\tcos_theta = max(-1.0, cos_theta)
\t
\ttheta = math.acos(cos_theta)
\treturn theta;

# Return the point adjacent to point 1 closest to point 2 
def get_cast_point(x1, y1, x2, y2):
\tadjacents = []
\tfor xmod in [-1, 0, 1]:
\t\tfor ymod in [-1, 0, 1]:
\t\t\tif xmod == ymod == 0:
\t\t\t\tcontinue
\t\t\tadjacents.append(Point(x1 + xmod, y1 + ymod))
\treturn min(adjacents, key=lambda p: distance(p, Point(x2, y2)))
'''

with open('src/engine/Geometry.py', 'w', encoding='utf-8') as f:
    f.write(geometry_content)
print("Created Geometry.py")

# ============================================================
# 2. Create Color.py (lines 285-325)
# ============================================================
color_content = '''import random

def tween(start, end, t):
\treturn (1 - t) * start + t * end

class Color:
\tdef __init__(self, r=255, g=255, b=255):
\t\tself.r = int(r)
\t\tself.g = int(g)
\t\tself.b = int(b)

\tdef __hash__(self):
\t\treturn hash((self.r, self.b, self.g))

\tdef __eq__(self, other):
\t\treturn self.r == other.r and self.g == other.g and self.b == other.b

\tdef __str__(self):
\t\treturn "<Color %d %d %d>" % (self.r, self.g, self.b)

\tdef to_tup(self):
\t\treturn (self.r, self.g, self.b)

def random_color(min=0, max=255):
\treturn Color(random.randint(min, max), random.randint(min, max), random.randint(min, max))

def tween_color(start, end, t):
\treturn Color(
\t\t\ttween(start.r, end.r, t),
\t\t\ttween(start.g, end.g, t),
\t\t\ttween(start.b, end.b, t)
\t\t)

COLOR_BLACK = Color(0, 0, 0)
COLOR_ARTIFACT = Color(252, 186, 3)
COLOR_CONSUMABLE = Color(31, 255, 75)
COLOR_MANA = Color(125, 125, 255)
COLOR_OMEGA = Color(255, 217, 102)

COLOR_DAMAGE = Color(215, 0, 0)
COLOR_CHARGES = Color(255, 128, 0)
COLOR_RANGE = Color(180, 100, 255)

COLOR_SHIELD = Color(77, 253, 252)
'''

with open('src/engine/Color.py', 'w', encoding='utf-8') as f:
    f.write(color_content)
print("Created Color.py")

# ============================================================
# 3. Create Event.py (lines 138-189)
# ============================================================
event_content = '''from collections import namedtuple, defaultdict

EventOnSpellCast = namedtuple("EventOnSpellCast", "spell caster x y pay_costs")
EventOnItemUsed = namedtuple("EventOnItemUsed", "unit item")
EventOnDeath = namedtuple("EventOnDeath", "unit damage_event")
EventOnPropEnter = namedtuple("EventOnPropEnter", "unit prop")
EventOnPreDamaged = namedtuple("EventOnPreDamaged", "unit damage unresisted_damage damage_type source")
EventOnDamaged = namedtuple("EventOnDamaged", "unit damage damage_type source")
EventOnHealed = namedtuple("EventOnHealed", "unit heal source")
EventOnItemPickup = namedtuple("EventOnItemPickup", "item")
EventOnBuffApply = namedtuple("EventOnBuffApply", "buff unit")
EventOnBuffRemove = namedtuple("EventOnBuffRemove", "buff unit")
EventOnMoved = namedtuple("EventOnMoved", "unit x y teleport")
EventOnUnitAdded = namedtuple("EventOnUnitAdded", "unit")
EventOnUnitPreAdded = namedtuple("EventOnUnitPreAdded", "unit")
EventOnPass = namedtuple("EventOnPass", "unit")
EventOnSpendHP = namedtuple("EventOnSpendHP", "unit hp")
EventOnShieldRemoved = namedtuple("EventOnShieldRemoved", "unit")

class EventHandler():
\t# A system for dynamically registering and unregistering from global or entity scoped events
\t# This is meant for flexible content like spells and buffs
\t# Global game rules should not use dynamic subscriptions, they should be static in code.
\t# We only need this because iterating over every buff on every character every time anything happened would be impractical

\tdef __init__(self):
\t\tself._queue = []
\t\tself._handlers = defaultdict(lambda : defaultdict(list))

\tdef register_global_trigger(self, event_type, handler):
\t\tassert(isinstance(event_type, type))
\t\tself._handlers[event_type][None].append(handler)

\tdef unregister_global_trigger(self, event_type, handler):
\t\tassert(isinstance(event_type, type))
\t\tself._handlers[event_type][None].remove(handler)

\tdef register_entity_trigger(self, event_type, entity, handler):
\t\tassert(isinstance(event_type, type))
\t\tself._handlers[event_type][entity].append(handler)

\tdef unregister_entity_trigger(self, event_type, entity, handler):
\t\tassert(isinstance(event_type, type))
\t\tself._handlers[event_type][entity].remove(handler)

\tdef raise_event(self, event, entity=None):
\t\t# Record state of list once to ignore changes to the list caused by subscriptions
\t\tif entity:
\t\t\tfor handler in list(self._handlers[type(event)][entity]):
\t\t\t\thandler(event)

\t\tglobal_handlers = list(self._handlers[type(event)][None])
\t\tfor handler in global_handlers:
\t\t\thandler(event)
'''

with open('src/engine/Event.py', 'w', encoding='utf-8') as f:
    f.write(event_content)
print("Created Event.py")

# ============================================================
# 4. Create Effect.py (lines 335-389)
# ============================================================
effect_content = '''from Color import tween_color

class Effect(object):
\tdef __init__(self, x, y, start_color, end_color, frames):
\t\tself.x = x
\t\tself.y = y
\t\tself.start_color = start_color
\t\tself.end_color = end_color
\t\tself.color = start_color
\t\tself.frames = frames
\t\tself.frames_left = frames
\t\tself.minor = False
\t\tself.speed = 1

\tdef advance(self):
\t\tt = (self.frames - self.frames_left) / float(self.frames)
\t\tself.color = tween_color(self.start_color, self.end_color, t)
\t\tself.frames_left = self.frames_left - 1

\tdef __reduce__(self):
\t\tassert(False)


class Cloud():
\tdef __init__(self):
\t\tself.is_player_controlled = False
\t\tself.is_alive = True
\t\tself.asset = None
\t\tpass

\tdef advance(self):
\t\tself.duration -= 1
\t\tself.on_advance()
\t\tif self.duration <= 0 and self.is_alive:
\t\t\tself.kill()
\t\treturn True

\tdef kill(self):
\t\tassert(self.is_alive)
\t\tself.on_expire()
\t\tself.level.remove_obj(self)
\t\tself.is_alive = False

\tdef can_be_replaced_by(self, new_cloud):
\t\treturn True

\tdef on_advance(self):
\t\tpass

\tdef on_expire(self):
\t\tpass

\tdef on_unit_enter(self, unit):
\t\tpass

\tdef on_damage(self, dtype):
\t\tpass
'''

with open('src/engine/Effect.py', 'w', encoding='utf-8') as f:
    f.write(effect_content)
print("Created Effect.py")

# ============================================================
# 5. Now modify Level.py: replace extracted code with imports
# ============================================================

# Strategy: Add import lines at the top, then comment-replace the original blocks
# with pass-through comments. We use regex to find and replace specific blocks.

# Read the original again (clean from git)
with open('src/engine/Level.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Add imports after "import os\n" (line 8)
import_block = """
# Extracted modules
from Geometry import *
from Color import *
from Event import *
from Effect import *
"""

# Insert after "import os\n\n" 
content = content.replace(
    'import os\n\nlogger = None\n\nPoint = namedtuple("Point", "x y")',
    'import os\n' + import_block + '\nlogger = None'
)

# Remove the Point definition (now in Geometry.py)
# Already handled above

# Remove distance function (lines 59-65)
content = content.replace(
    '''def distance(p1, p2, diag=False, euclidean=True):
\tif diag:
\t\treturn max(abs(p1.x - p2.x), abs(p1.y - p2.y))
\tif euclidean:
\t\treturn math.sqrt(math.pow((p1.x - p2.x), 2) + math.pow((p1.y - p2.y), 2))
\t
\treturn abs(p1.x - p2.x) + abs(p1.y - p2.y)''',
    '# distance() moved to Geometry.py'
)

# Remove dot_product
content = content.replace(
    '''def dot_product(x1, y1, x2, y2):
\treturn x1 * x2 + y1 * y2''',
    '# dot_product() moved to Geometry.py'
)

# Remove get_min_angle
content = content.replace(
    '''# Returns the minimum angle between the lines AB and AC
def get_min_angle(A_x, A_y, B_x, B_y, C_x, C_y):
\tAB_x = B_x - A_x
\tAB_y = B_y - A_y
\tAC_x = C_x - A_x
\tAC_y = C_y - A_y

\tlen_AB = math.sqrt(dot_product(AB_x, AB_y, AB_x, AB_y))
\tlen_AC = math.sqrt(dot_product(AC_x, AC_y, AC_x, AC_y))

\t# return 0 if 2 of the points are the same
\tif len_AB == 0 or len_AC == 0:
\t\treturn 0

\tcos_theta = dot_product(AB_x, AB_y, AC_x, AC_y) / (len_AB * len_AC)
\tcos_theta = min(1.0, cos_theta)
\tcos_theta = max(-1.0, cos_theta)
\t
\ttheta = math.acos(cos_theta)
\treturn theta;''',
    '# get_min_angle() moved to Geometry.py'
)

# Remove get_cast_point
content = content.replace(
    '''# Return the point adjacent to point 1 closest to point 2 
def get_cast_point(x1, y1, x2, y2):
\tadjacents = []
\tfor xmod in [-1, 0, 1]:
\t\tfor ymod in [-1, 0, 1]:
\t\t\tif xmod == ymod == 0:
\t\t\t\tcontinue
\t\t\tadjacents.append(Point(x1 + xmod, y1 + ymod))
\treturn min(adjacents, key=lambda p: distance(p, Point(x2, y2)))''',
    '# get_cast_point() moved to Geometry.py'
)

# Remove EventOnXxx namedtuples and EventHandler
content = content.replace(
    '''EventOnSpellCast = namedtuple("EventOnSpellCast", "spell caster x y pay_costs")
EventOnItemUsed = namedtuple("EventOnItemUsed", "unit item")
EventOnDeath = namedtuple("EventOnDeath", "unit damage_event")
EventOnPropEnter = namedtuple("EventOnPropEnter", "unit prop")
EventOnPreDamaged = namedtuple("EventOnPreDamaged", "unit damage unresisted_damage damage_type source")
EventOnDamaged = namedtuple("EventOnDamaged", "unit damage damage_type source")
EventOnHealed = namedtuple("EventOnHealed", "unit heal source")
EventOnItemPickup = namedtuple("EventOnItemPickup", "item")
EventOnBuffApply = namedtuple("EventOnBuffApply", "buff unit")
EventOnBuffRemove = namedtuple("EventOnBuffRemove", "buff unit")
EventOnMoved = namedtuple("EventOnMoved", "unit x y teleport")
EventOnUnitAdded = namedtuple("EventOnUnitAdded", "unit")
EventOnUnitPreAdded = namedtuple("EventOnUnitPreAdded", "unit")
EventOnPass = namedtuple("EventOnPass", "unit")
EventOnSpendHP = namedtuple("EventOnSpendHP", "unit hp")
EventOnShieldRemoved = namedtuple("EventOnShieldRemoved", "unit")''',
    '# Event namedtuples moved to Event.py'
)

# Remove EventHandler class
event_handler_text = '''class EventHandler():
\t# A system for dynamically registering and unregistering from global or entity scoped events
\t# This is meant for flexible content like spells and buffs
\t# Global game rules should not use dynamic subscriptions, they should be static in code.
\t# We only need this because iterating over every buff on every character every time anything happened would be impractical

\tdef __init__(self):
\t\tself._queue = []
\t\tself._handlers = defaultdict(lambda : defaultdict(list))

\tdef register_global_trigger(self, event_type, handler):
\t\tassert(isinstance(event_type, type))
\t\tself._handlers[event_type][None].append(handler)

\tdef unregister_global_trigger(self, event_type, handler):
\t\tassert(isinstance(event_type, type))
\t\tself._handlers[event_type][None].remove(handler)

\tdef register_entity_trigger(self, event_type, entity, handler):
\t\tassert(isinstance(event_type, type))
\t\tself._handlers[event_type][entity].append(handler)

\tdef unregister_entity_trigger(self, event_type, entity, handler):
\t\tassert(isinstance(event_type, type))
\t\tself._handlers[event_type][entity].remove(handler)

\tdef raise_event(self, event, entity=None):
\t\t# Record state of list once to ignore changes to the list caused by subscriptions
\t\tif entity:
\t\t\tfor handler in list(self._handlers[type(event)][entity]):
\t\t\t\thandler(event)

\t\tglobal_handlers = list(self._handlers[type(event)][None])
\t\tfor handler in global_handlers:
\t\t\thandler(event)'''

content = content.replace(event_handler_text, '# EventHandler moved to Event.py')

# Remove Color class and related functions/constants
content = content.replace(
    '''def tween(start, end, t):
\treturn (1 - t) * start + t * end

class Color:
\tdef __init__(self, r=255, g=255, b=255):
\t\tself.r = int(r)
\t\tself.g = int(g)
\t\tself.b = int(b)

\tdef __hash__(self):
\t\treturn hash((self.r, self.b, self.g))

\tdef __eq__(self, other):
\t\treturn self.r == other.r and self.g == other.g and self.b == other.b

\tdef __str__(self):
\t\treturn "<Color %d %d %d>" % (self.r, self.g, self.b)

\tdef to_tup(self):
\t\treturn (self.r, self.g, self.b)

def random_color(min=0, max=255):
\treturn Color(random.randint(min, max), random.randint(min, max), random.randint(min, max))

def tween_color(start, end, t):
\treturn Color(
\t\t\ttween(start.r, end.r, t),
\t\t\ttween(start.g, end.g, t),
\t\t\ttween(start.b, end.b, t)
\t\t)''',
    '# Color, tween, tween_color, random_color moved to Color.py'
)

content = content.replace(
    '''COLOR_BLACK = Color(0, 0, 0)
COLOR_ARTIFACT = Color(252, 186, 3)
COLOR_CONSUMABLE = Color(31, 255, 75)
COLOR_MANA = Color(125, 125, 255)
COLOR_OMEGA = Color(255, 217, 102)

COLOR_DAMAGE = Color(215, 0, 0)
COLOR_CHARGES = Color(255, 128, 0)
COLOR_RANGE = Color(180, 100, 255)

COLOR_SHIELD = Color(77, 253, 252)''',
    '# Color constants moved to Color.py'
)

# Remove Effect class
content = content.replace(
    '''class Effect(object):
\tdef __init__(self, x, y, start_color, end_color, frames):
\t\tself.x = x
\t\tself.y = y
\t\tself.start_color = start_color
\t\tself.end_color = end_color
\t\tself.color = start_color
\t\tself.frames = frames
\t\tself.frames_left = frames
\t\tself.minor = False
\t\tself.speed = 1

\tdef advance(self):
\t\tt = (self.frames - self.frames_left) / float(self.frames)
\t\tself.color = tween_color(self.start_color, self.end_color, t)
\t\tself.frames_left = self.frames_left - 1

\tdef __reduce__(self):
\t\tassert(False)''',
    '# Effect class moved to Effect.py'
)

# Remove Cloud class
content = content.replace(
    '''class Cloud():
\tdef __init__(self):
\t\tself.is_player_controlled = False
\t\tself.is_alive = True
\t\tself.asset = None
\t\tpass

\tdef advance(self):
\t\tself.duration -= 1
\t\tself.on_advance()
\t\tif self.duration <= 0 and self.is_alive:
\t\t\tself.kill()
\t\treturn True

\tdef kill(self):
\t\tassert(self.is_alive)
\t\tself.on_expire()
\t\tself.level.remove_obj(self)
\t\tself.is_alive = False

\tdef can_be_replaced_by(self, new_cloud):
\t\treturn True

\tdef on_advance(self):
\t\tpass

\tdef on_expire(self):
\t\tpass

\tdef on_unit_enter(self, unit):
\t\tpass

\tdef on_damage(self, dtype):
\t\tpass''',
    '# Cloud class moved to Effect.py'
)

# Remove unused imports that are now handled in sub-modules
# (Keep them in Level.py since other things may use them too)

with open('src/engine/Level.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("Modified Level.py - replaced extracted code with import comments")
print("Done!")
