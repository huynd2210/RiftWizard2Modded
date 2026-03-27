
import sys
import os

# Add src to path
sys.path.append(os.path.join(os.getcwd(), 'src'))
sys.path.append(os.path.join(os.getcwd(), 'src', 'engine'))
sys.path.append(os.path.join(os.getcwd(), 'src', 'engine', 'props'))
sys.path.append(os.path.join(os.getcwd(), 'src', 'content'))
sys.path.append(os.path.join(os.getcwd(), 'src', 'ui'))
sys.path.append(os.path.join(os.getcwd(), 'src', 'view', 'rendering'))

files_to_check = [
    'src/ui/sprite.py',
    'src/view/rendering/sprite.py',
    'src/tests/test_game_state.py',
    'src/tests/test_content_smoke.py',
    'src/content/Variants.py',
    'src/content/Upgrades.py',
    'src/content/Spells.py',
    'src/content/RareMonsters.py',
    'src/content/Monsters.py'
]

def check_file(path):
    print(f"Checking {path}...")
    with open(path, 'r') as f:
        content = f.read()
    
    # We want to check if SimpleMeleeAttack is available in the global scope of the module
    # We can try to import the module.
    
    # Convert path to module name
    mod_name = path.replace('/', '.').replace('\\', '.').replace('.py', '')
    if mod_name.startswith('src.'):
        mod_name = mod_name[4:]
    
    try:
        # Some modules might fail to import due to other issues, so we'll try to just check imports
        import importlib
        # We need to handle the fact that these are often not in a proper package
        # For simplicity, let's just grep the file for imports of SimpleMeleeAttack or CommonContent
        
        has_direct = 'from CommonContent import SimpleMeleeAttack' in content or 'from CommonContent import *' in content
        has_indirect = False
        if 'from Monsters import *' in content:
            has_indirect = True
        if 'from Spells import *' in content:
            has_indirect = True
            
        print(f"  Direct: {has_direct}, Indirect: {has_indirect}")
        
        if 'SimpleMeleeAttack' in content and not (has_direct or has_indirect):
            print(f"  WARNING: SimpleMeleeAttack used but no obvious import in {path}")
            return False
    except Exception as e:
        print(f"  Error checking {path}: {e}")
    return True

for f in files_to_check:
    check_file(f)
