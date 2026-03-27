"""Remove Sprite, action namedtuples, and Item class from Level.py; add import from Item.py."""

with open('src/engine/Level.py', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add 'from Item import *' after 'from Spell import *'
content = content.replace(
    'from Spell import *\n',
    'from Spell import *\nfrom Item import *\n'
)

# 2. Remove Sprite class
old_sprite = """class Sprite:
\tdef __init__(self, char, color=Color()):
\t\tself.char = char
\t\tself.color = color
\t\tself.bg_color = None
\t\tself.face_left = False"""
content = content.replace(old_sprite, '# Sprite class moved to Item.py')

# 3. Remove action namedtuples
old_actions = """MoveAction = namedtuple("MoveAction", "x y")
CastAction = namedtuple("CastAction", "spell x y")
PassAction = namedtuple("PassAction", "")
StunnedAction = namedtuple("StunnedAction", "buff duration")"""
content = content.replace(old_actions, '# Action namedtuples moved to Item.py')

# 4. Remove Item class
old_item = """class Item(object):

\tdef __init__(self):
\t\tself.sprite = Sprite("!", Color(255, 255, 255))
\t\tself.buff = None
\t\tself.name = "Unnamed Item"
\t\tself.description = "Undescribed Item"
\t\tself.cost = 1
\t\tself.visible = True
\t\tself.spell = None
\t\tself.quantity = 1
\t\tself.asset = None

\tdef set_spell(self, spell):
\t\tspell.range = 0
\t\tspell.on_init()
\t\tif spell.range == 0:
\t\t\tspell.self_cast = True
\t\tself.spell = spell
\t\tspell.item = self
\t\tspell.name = self.name

\t\tif not spell.description:
\t\t\tspell.description = self.description

\tdef get_asset(self):
\t\tasset = ['tiles', 'items', 'animated', self.name.lower().replace(' ', '_')]
\t\t# use generic trinket asset if specific asset is not present
\t\tif not os.path.exists(os.path.join('rl_data', *asset) + '.png'):
\t\t\tasset = ['tiles', 'items', 'animated', 'trinket']
\t\t
\t\treturn asset"""
content = content.replace(old_item, '# Item class moved to Item.py')

with open('src/engine/Level.py', 'w', encoding='utf-8') as f:
    f.write(content)

print('Level.py updated successfully')
