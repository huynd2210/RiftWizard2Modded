import sys
import ast
import importlib

sys.path.append(r'c:\Games\Rift Wizard 2\RiftWizMod\src\engine')
sys.path.append(r'c:\Games\Rift Wizard 2\RiftWizMod\src\content')
sys.path.append(r'c:\Games\Rift Wizard 2\RiftWizMod\src\ui')
sys.path.append(r'c:\Games\Rift Wizard 2\RiftWizMod\src')
sys.path.append(r'c:\Games\Rift Wizard 2\RiftWizMod')

file_content = open(r'c:\Games\Rift Wizard 2\RiftWizMod\src\engine\LevelGen.py', 'r', encoding='utf-8').read()
tree = ast.parse(file_content)

used_names = set(node.id for node in ast.walk(tree) if isinstance(node, ast.Name))

modules = ['FinalBosses', 'LevelGenHelpers', 'BossSpawns', 'RareMonsters', 'Shrines', 'Equipment', 'Consumables', 'Spells', 'Monsters', 'Level']

import_map = {m: [] for m in modules}

import builtins
builtins_names = dir(builtins)

for m in modules:
    try:
        mod = importlib.import_module(m)
        mod_exports = set(dir(mod)) - set(builtins_names)
        
        for name in list(used_names):
            if name in mod_exports and not name.startswith('_'):
                import_map[m].append(name)
                used_names.remove(name)
    except Exception as e:
        print(f'Error importing {m}: {e}')

with open('fix_imports.txt', 'w', encoding='utf-8') as f:
    for m in reversed(modules):
        if import_map[m]:
            f.write(f'from {m} import {", ".join(sorted(import_map[m]))}\n')
