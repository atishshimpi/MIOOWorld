# scripts/bootstrap.py

import sys
import os

PROJECT_ROOT = os.path.dirname(__file__)

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

print(f"[BOOTSTRAP] Project root added to sys.path: {PROJECT_ROOT}")
