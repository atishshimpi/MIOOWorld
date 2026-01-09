# bootstrap.py
# SAFE bootstrap — no runtime imports

import sys

PROJECT_ROOT = r"C:\MIOO_Blender\scripts"

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

print("[BOOTSTRAP] Project root added to sys.path:", PROJECT_ROOT)

