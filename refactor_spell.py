"""Remove Spell class and helpers from Level.py, add import from Spell.py."""

with open('src/engine/Level.py', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add 'from Spell import *' after the existing extracted module imports
content = content.replace(
    'from Effect import *\n',
    'from Effect import *\nfrom Spell import *\n'
)

# 2. Remove is_stat_pct
old = "def is_stat_pct(stat):\n\treturn False\n\n\t#return stat in [\n\t#\t'damage', \n\t#\t'minion_damage', \n\t#\t'minion_health', \n\t#\t'heal', \n\t#\t'duration', \n\t#\t'minion_duration'\n\t#]"
content = content.replace(old, '# is_stat_pct() moved to Spell.py')

# 3. Remove stat_names
old = """stat_names = [
\t\t\t'range',
\t\t\t'max_charges',
\t\t\t'damage', 
\t\t\t'radius',
\t\t\t'duration',
\t\t\t'minion_duration',
\t\t\t'minion_damage',
\t\t\t'breath_damage',
\t\t\t'minion_health',
\t\t\t'minion_range',
\t\t\t'heal',
\t\t\t'num_targets',
\t\t\t'cascade_range',
\t\t\t'shields',
\t\t\t'max_channel',
\t\t\t'num_summons',
\t\t]"""
content = content.replace(old, '# stat_names moved to Spell.py')

# 4. Remove format_attr
old = """def format_attr(attr):

\tif is_stat_pct(attr):
\t\tattr = "% " + attr

\tattr = ' '.join(w.capitalize() for w in attr.replace('_', ' ').split())

\treturn attr"""
content = content.replace(old, '# format_attr() moved to Spell.py')

# 5. Remove attr_explanations and explain_attr
old = """attr_explanations = {
\t'minion_damage': 'damage dealt by primary attack skills'


}
def explain_attr(attr):

\tif attr in attr_explanations:
\t\treturn attr_explanations[attr]
\telse:
\t\treturn format_attr(attr)"""
content = content.replace(old, '# attr_explanations and explain_attr() moved to Spell.py')

# 6. Remove RANGE_GLOBAL
content = content.replace('RANGE_GLOBAL = 50\n', '# RANGE_GLOBAL moved to Spell.py\n')

# 7. Remove the Spell class
spell_start_marker = 'class Spell(object):'
spell_end_marker = "\tdef refund_charges(self, charges):\n\t\tself.cur_charges += charges\n\t\tself.cur_charges = min(self.cur_charges, self.get_stat('max_charges'))\n"

idx_start = content.index(spell_start_marker)
idx_end = content.index(spell_end_marker) + len(spell_end_marker)
content = content[:idx_start] + '# Spell class moved to Spell.py\n' + content[idx_end:]

with open('src/engine/Level.py', 'w', encoding='utf-8') as f:
    f.write(content)

print('Level.py updated successfully')
