"""Remove Upgrade, Equipment, and SpellUpgrade from Level.py and import them."""

with open('src/engine/Level.py', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Replace Upgrade class
old_upgrade = """class Upgrade(Buff):

\tdef __init__(self):
\t\tBuff.__init__(self)
\t\tself.level = 0
\t\tself.tags = []
\t\tself.description = ""
\t\tself.prereq = None
\t\tself.on_init()
\t\tself.keystone = False
\t\tself.stack_type = STACK_INTENSITY
\t\tself.max_stacks = 1
\t\tself.buff_type = BUFF_TYPE_PASSIVE
\t\tself.shrine_name = None

\tdef fmt_dict(self):
\t\td = {}
\t\tfor stat in stat_names:
\t\t\tif hasattr(self, stat):
\t\t\t\td[stat] = self.get_stat(stat)
\t\treturn d

\tdef get_stat(self, attr, base=None):
\t\tif base is None:
\t\t\tbase = getattr(self, attr, 0)
\t\tif self.owner:
\t\t\treturn self.owner.get_stat(base, self, attr)
\t\telse:
\t\t\treturn base"""
content = content.replace(old_upgrade, '# Upgrade class moved to Upgrade.py\nfrom Upgrade import *')

# 2. Replace Equipment class
old_equipment = """class Equipment(Buff):

\tdef __init__(self):

\t\tself.slot = -1
\t\tself.level = 0
\t\tself.asset_name = None
\t\tself.recolor_primary = False
\t\tself.recolor_secondary = False

\t\tBuff.__init__(self)
\t\t
\t\tself.buff_type = BUFF_TYPE_ITEM
\t\tself.stack_type = STACK_INTENSITY  # Allow multiples of same item to stack

\tdef __str__(self):
\t\treturn "Equipment: %s" % self.name

\tdef get_asset(self):
\t\tasset = ['tiles', 'items', 'equipment', self.name.lower().replace(' ', '_') if not self.asset_name else self.asset_name]
\t\t# use generic trinket asset if specific asset is not present
\t\tif not os.path.exists(os.path.join('rl_data', *asset) + '.png'):

\t\t\tif self.slot == ITEM_SLOT_AMULET:
\t\t\t\tasset = ['tiles', 'items', 'equipment', 'generic_amulet']
\t\t\tif self.slot == ITEM_SLOT_STAFF:
\t\t\t\tasset = ['tiles', 'items', 'equipment', 'generic_staff']
\t\t\tif self.slot == ITEM_SLOT_BOOTS:
\t\t\t\tasset = ['tiles', 'items', 'equipment', 'generic_boots']
\t\t\tif self.slot == ITEM_SLOT_ROBE:
\t\t\t\tasset = ['tiles', 'items', 'equipment', 'generic_robe']
\t\t\tif self.slot == ITEM_SLOT_HEAD:
\t\t\t\tasset = ['tiles', 'items', 'equipment', 'generic_hat']
\t\t\t
\t\treturn asset"""
content = content.replace(old_equipment, '# Equipment class moved to Upgrade.py')

# 3. Replace SpellUpgrade class
old_spell_upgrade = """class SpellUpgrade(Upgrade):

\tdef __init__(self, spell, attribute, amount, level=1, tags=None, name=None, desc=None, exc_class=None):
\t\tUpgrade.__init__(self)
\t\tself.spell = type(spell)
\t\tself.attribute = attribute.replace('_', ' ')
\t\tself.spell_bonuses[type(spell)][attribute] = amount
\t\tself.name = name if name else format_attr(attribute)
\t\tself.tags = tags if tags else list(spell.tags)
\t\tself.description = desc
\t\tself.prereq = spell
\t\tself.level = level
\t\tself.amount = amount
\t\tself.exc_class = exc_class"""
content = content.replace(old_spell_upgrade, '# SpellUpgrade class moved to Upgrade.py')

with open('src/engine/Level.py', 'w', encoding='utf-8') as f:
    f.write(content)

print('Level.py updated successfully')
