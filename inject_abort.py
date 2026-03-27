import os
with open('src/engine/Buff.py', 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace('class Buff(object):', 'ABORT_BUFF_APPLY = 99\n\nclass Buff(object):')

with open('src/engine/Buff.py', 'w', encoding='utf-8') as f:
    f.write(content)
