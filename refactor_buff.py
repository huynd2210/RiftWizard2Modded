"""Python script to isolate Buff class and its subclasses into Buff.py"""
import os

with open('src/engine/Level.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

buff_start = -1
buff_end = -1
for i, line in enumerate(lines):
    if line.startswith('STACK_NONE = 0'):
        buff_start = i
    if line.startswith('class Unit(object):'):
        buff_end = i
        break

buff_type_start = -1
for i, line in enumerate(lines):
    if line.startswith('BUFF_TYPE_PASSIVE = 0'):
        buff_type_start = i
        break

if buff_start == -1 or buff_end == -1 or buff_type_start == -1:
    print("Could not find bounds")
    exit(1)

buff_lines = lines[buff_start:buff_end]
buff_type_lines = lines[buff_type_start:buff_type_start+5]

# Now we process buff_lines to add _Level. where appropriate
# Let's replace: Tags, are_hostile, EventOnMoved, etc.
# Actually, it's safer to just do `import Level as _Level` and use simple string replacement 
# for things we know are from Level.

processed_lines = []
for line in buff_lines:
    for word in ['EventOnDamaged', 'EventOnPreDamaged', 'EventOnPass', 'EventOnDeath']:
        line = line.replace(word, '_Event.' + word)
    for word in ['Tags.', 'are_hostile(', 'TEAM_PLAYER', 'is_stat_pct', 'stat_names']:
        line = line.replace('Tags.', '_Level.Tags.')
        line = line.replace('are_hostile(', '_Level.are_hostile(')
        line = line.replace('TEAM_PLAYER', '_Level.TEAM_PLAYER')
        line = line.replace('is_stat_pct(', '_Spell.is_stat_pct(')
        line = line.replace('stat_names', '_Spell.stat_names')
    processed_lines.append(line)

imports = """import Level as _Level
import Spell as _Spell
import Event as _Event
from Color import Color
from Geometry import Point
from collections import defaultdict
import math

"""

with open('src/engine/Buff.py', 'w', encoding='utf-8') as f:
    f.write(imports)
    f.writelines(buff_type_lines + ['\n'])
    f.writelines(processed_lines)

# Now modify Level.py
new_lines = lines[:buff_start] + ["from Buff import *\n\n"] + lines[buff_end:buff_type_start] + lines[buff_type_start+5:]

with open('src/engine/Level.py', 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

print("Buff extraction script completed.")
