# utils/invariants.py

import bpy


def assert_world_initialized():
    if "MIOO_STEP_1" not in bpy.context.scene:
        raise RuntimeError("World ground not initialized (STEP 1 missing)")


def assert_camera_exists():
    cameras = [obj for obj in bpy.data.objects if obj.type == 'CAMERA']
    if not cameras:
        raise RuntimeError("No camera found in the scene")
