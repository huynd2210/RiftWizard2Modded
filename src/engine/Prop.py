import sys
import os

# Add the parent directory to sys.path to allow absolute imports of the engine package
_cur_dir = os.path.dirname(os.path.abspath(__file__))
_src_dir = os.path.dirname(_cur_dir)
if _src_dir not in sys.path:
    sys.path.append(_src_dir)

from engine.props import *
