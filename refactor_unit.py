"""Python script to isolate Unit class into Unit.py"""
import os

with open('src/engine/Level.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

unit_start = -1
unit_end = -1
for i, line in enumerate(lines):
    if line.startswith('class Unit(object):'):
        unit_start = i
    if line.startswith('TILE_FLOOR = 0'):
        unit_end = i
        break

if unit_start == -1 or unit_end == -1:
    print("Could not find bounds")
    exit(1)

unit_lines = lines[unit_start:unit_end]

# Replace usages in unit_lines to point to correct modules
processed_lines = []
for line in unit_lines:
    line = line.replace('Tags.', '_Level.Tags.')
    line = line.replace('are_hostile(', '_Level.are_hostile(')
    line = line.replace('is_stat_pct(', '_Spell.is_stat_pct(')
    line = line.replace('stat_names', '_Spell.stat_names')
    processed_lines.append(line)

imports = """import Level as _Level
import Spell as _Spell
from Level import TEAM_ENEMY, TEAM_PLAYER, ITEM_SLOT_AMULET, tween_color
from Buff import Buff, BUFF_TYPE_PASSIVE, BUFF_TYPE_CURSE, BUFF_TYPE_BLESS, Stun, Silence, FearBuff, BlindBuff, ChannelBuff, ABORT_BUFF_APPLY
from Event import EventOnPass, EventOnBuffApply, EventOnBuffRemove, EventOnDeath, EventOnUnitAdded
from Item import MoveAction, CastAction, PassAction, StunnedAction, Sprite
from Prop import EquipPickup
from Geometry import Point, distance
from Color import Color
from collections import defaultdict
import random
import math
import logging
import tcod as libtcod

"""

with open('src/engine/Unit.py', 'w', encoding='utf-8') as f:
    f.write(imports)
    f.writelines(processed_lines)

# Now modify Level.py
new_lines = lines[:unit_start] + ["from Unit import *\n\n"] + lines[unit_end:]

with open('src/engine/Level.py', 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

print("Unit extraction script completed.")
