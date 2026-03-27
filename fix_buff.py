"""Python script to fix Buff.py's multiplied prefixes"""
import os

with open('src/engine/Buff.py', 'r', encoding='utf-8') as f:
    text = f.read()

text = text.replace('_Level._Level._Level._Level._Level.', '_Level.')
text = text.replace('_Spell._Spell._Spell._Spell._Spell.', '_Spell.')
text = text.replace('_Event._Event._Event._Event.', '_Event.')

with open('src/engine/Buff.py', 'w', encoding='utf-8') as f:
    f.write(text)

print("Buff.py cleanup script completed.")
