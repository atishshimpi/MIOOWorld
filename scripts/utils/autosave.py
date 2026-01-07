import bpy
import os
from datetime import datetime

AUTOSAVE_PREFIX = "MIOO_AUTOSAVE"
MAX_AUTOSAVES = 5


def _autosave_dir():
    if bpy.data.filepath:
        return os.path.dirname(bpy.data.filepath)
    return os.getcwd()


def autosave():
    try:
        base_dir = _autosave_dir()
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{AUTOSAVE_PREFIX}_{timestamp}.blend"
        path = os.path.join(base_dir, filename)

        bpy.ops.wm.save_as_mainfile(filepath=path, copy=True)
        print(f"[INFO] Autosaved to {path}")

        _cleanup_old_autosaves(base_dir)

    except Exception as e:
        # Autosave must NEVER crash execution
        print(f"[WARN] Autosave skipped: {e}")


def _cleanup_old_autosaves(folder):
    files = sorted(
        f for f in os.listdir(folder)
        if f.startswith(AUTOSAVE_PREFIX) and f.endswith(".blend")
    )

    while len(files) > MAX_AUTOSAVES:
        old = files.pop(0)
        try:
            os.remove(os.path.join(folder, old))
        except Exception:
            pass
