"""Python script to extract Prop classes from Level.py"""
import os

with open('src/engine/Level.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

prop_start = -1
prop_end = -1

for i, line in enumerate(lines):
    if line.startswith('class Prop(object):'):
        prop_start = i
    if line.startswith('class Level(object):'):
        prop_end = i
        break

if prop_start == -1 or prop_end == -1:
    print("Could not find bounds")
    exit(1)

prop_lines = lines[prop_start:prop_end]

# What does Prop.py need?
imports = """import random
from collections import namedtuple
import Level as _Level
from Level import Sprite, Color, Tags, LAST_LEVEL, TEAM_PLAYER, EventOnItemPickup, COLOR_MANA
from Level import Knowledges, Upgrade, Item, Equipment, Buff, Spell, Unit
from Level import tween_color, CHAR_SMALL_DOT
"""

with open('src/engine/Prop.py', 'w', encoding='utf-8') as f:
    f.write(imports + "\n")
    f.writelines(prop_lines)

# Now modify Level.py
new_lines = lines[:prop_start] + ["from Prop import *\n\n"] + lines[prop_end:]

with open('src/engine/Level.py', 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

print("Prop extraction successful")
