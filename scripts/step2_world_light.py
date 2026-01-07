import bpy
import math
from utils.autosave import autosave
from utils.logger import info, error

SUN_NAME = "WORLD_SUN"

try:
    # --- Early exit ---
    if bpy.context.scene.get("MIOO_LAST_COMPLETED_STEP") == "STEP_2_WORLD_LIGHT":
        info("STEP 2 already complete — skipping")
        raise SystemExit

    # --- Validate prerequisite ---
    if bpy.context.scene.get("MIOO_LAST_COMPLETED_STEP") != "STEP_1_WORLD_GROUND":
        raise RuntimeError(
            f"STEP 2 requires STEP_1_WORLD_GROUND "
            f"(current: {bpy.context.scene.get('MIOO_LAST_COMPLETED_STEP')})"
        )

    # --- Remove ALL lights ---
    for obj in list(bpy.data.objects):
        if obj.type == 'LIGHT':
            bpy.data.objects.remove(obj, do_unlink=True)
    info("Cleared existing lights")

    # --- Create Sun ---
    light_data = bpy.data.lights.new(SUN_NAME, type='SUN')
    sun = bpy.data.objects.new(SUN_NAME, light_data)
    bpy.context.collection.objects.link(sun)

    light_data.energy = 3.0
    light_data.angle = 0.0  # hard shadows (old GPU safe)
    light_data.color = (1.0, 1.0, 1.0)

    sun.rotation_euler = (
        math.radians(45),
        0.0,
        math.radians(-30),
    )

    # --- Validate ---
    suns = [
        o for o in bpy.data.objects
        if o.type == 'LIGHT' and o.data.type == 'SUN'
    ]
    if len(suns) != 1:
        raise RuntimeError(f"Expected 1 SUN, found {len(suns)}")

    # --- Commit ---
    bpy.context.scene["MIOO_LAST_COMPLETED_STEP"] = "STEP_2_WORLD_LIGHT"
    bpy.context.scene["MIOO_STEP_2"] = "WORLD_LIGHT_OK"

    autosave()
    info("STEP 2 complete — World light established")

except SystemExit:
    pass

except Exception as e:
    error(f"STEP 2 failed: {e}")
    raise
