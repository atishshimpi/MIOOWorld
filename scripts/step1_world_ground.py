import bpy
from utils.autosave import autosave
from utils.logger import info, error

GROUND_NAME = "WORLD_GROUND"

try:
    # --- Early exit ---
    if bpy.context.scene.get("MIOO_LAST_COMPLETED_STEP") == "STEP_1_WORLD_GROUND":
        info("STEP 1 already complete — skipping")
        raise SystemExit

    # --- Remove existing ground if any ---
    existing = bpy.data.objects.get(GROUND_NAME)
    if existing:
        bpy.data.objects.remove(existing, do_unlink=True)
        info("Removed existing WORLD_GROUND")

    # --- Create ground plane ---
    mesh = bpy.data.meshes.new(GROUND_NAME)
    ground = bpy.data.objects.new(GROUND_NAME, mesh)
    bpy.context.collection.objects.link(ground)

    mesh.from_pydata(
        [(-5, -5, 0), (5, -5, 0), (5, 5, 0), (-5, 5, 0)],
        [],
        [(0, 1, 2, 3)],
    )
    mesh.update()

    # --- Validate ---
    if bpy.data.objects.get(GROUND_NAME) is None:
        raise RuntimeError("WORLD_GROUND creation failed")

    # --- Commit ---
    bpy.context.scene["MIOO_LAST_COMPLETED_STEP"] = "STEP_1_WORLD_GROUND"
    bpy.context.scene["MIOO_STEP_1"] = "WORLD_GROUND_OK"

    autosave()
    info("STEP 1 complete — World ground established")

except SystemExit:
    pass

except Exception as e:
    error(f"STEP 1 failed: {e}")
    raise
