import os
import re

input_file = 'src/content/Equipment.py'
output_dir = 'src/content/equipment/'

if not os.path.exists(output_dir):
    os.makedirs(output_dir)

with open(input_file, 'r') as f:
    lines = f.readlines()

classes = []
current_class = None
globals_code = []

for line in lines:
    if line.startswith('class '):
        if current_class:
            classes.append(current_class)
        name = re.match(r'class (\w+)', line).group(1)
        current_class = {'name': name, 'lines': [line]}
    elif current_class:
        if line.startswith(' ') or line.startswith('\t') or line.strip() == '':
            current_class['lines'].append(line)
        else:
            classes.append(current_class)
            current_class = None
            globals_code.append(line)
    else:
        # Check if it's a global variable or function we want to keep in __init__
        # We'll skip the initial imports since they are in common.py
        if line.startswith('from ') or line.startswith('import '):
            continue
        # Skip CHEST_SIZE since it's in common.py
        if line.startswith('CHEST_SIZE ='):
            continue
        globals_code.append(line)

if current_class:
    classes.append(current_class)

# Write classes
for cls in classes:
    file_path = os.path.join(output_dir, f"{cls['name']}.py")
    with open(file_path, 'w') as f:
        f.write('from .common import *\n\n')
        f.writelines(cls['lines'])

# Write __init__.py
init_path = os.path.join(output_dir, '__init__.py')
with open(init_path, 'w') as f:
    f.write('from .common import *\n')
    for cls in classes:
        f.write(f"from .{cls['name']} import {cls['name']}\n")
    f.write('\n')
    f.writelines(globals_code)

print(f"Extracted {len(classes)} classes and created __init__.py")
