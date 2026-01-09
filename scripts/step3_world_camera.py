import bpy
import math
from utils.autosave import autosave
from utils.logger import info, error

CAMERA_NAME = "WORLD_CAMERA"

try:
    step_already_done = (
        bpy.context.scene.get("MIOO_LAST_COMPLETED_STEP")
        == "STEP_3_WORLD_CAMERA"
    )

    # --- Validate prerequisite ---
    if not step_already_done and bpy.context.scene.get("MIOO_LAST_COMPLETED_STEP") != "STEP_2_WORLD_LIGHT":
        raise RuntimeError(
            f"STEP 3 requires STEP_2_WORLD_LIGHT "
            f"(current: {bpy.context.scene.get('MIOO_LAST_COMPLETED_STEP')})"
        )

    if step_already_done:
        info("STEP 3 already complete — skipping camera creation")
    else:
        # --- Remove existing cameras ---
        for obj in list(bpy.data.objects):
            if obj.type == 'CAMERA':
                bpy.data.objects.remove(obj, do_unlink=True)
        info("Cleared existing cameras")

        # --- Create camera ---
        cam_data = bpy.data.cameras.new(CAMERA_NAME)
        cam = bpy.data.objects.new(CAMERA_NAME, cam_data)
        bpy.context.collection.objects.link(cam)

        cam.location = (0.0, -6.0, 1.2)
        cam.rotation_euler = (
            math.radians(15),
            0.0,
            0.0
        )

        cam_data.lens = 35.0
        bpy.context.scene.camera = cam

        # --- Validate ---
        cameras = [o for o in bpy.data.objects if o.type == 'CAMERA']
        if len(cameras) != 1:
            raise RuntimeError(f"Expected 1 CAMERA, found {len(cameras)}")
        if bpy.context.scene.camera != cameras[0]:
            raise RuntimeError("Camera is not active scene camera")

        # --- Commit step ---
        bpy.context.scene["MIOO_LAST_COMPLETED_STEP"] = "STEP_3_WORLD_CAMERA"
        bpy.context.scene["MIOO_STEP_3"] = "WORLD_CAMERA_OK"

        autosave()
        info("STEP 3 complete — Camera established")

    # ✅ ALWAYS ensure world readiness
    if not bpy.context.scene.get("MIOO_WORLD_READY"):
        bpy.context.scene["MIOO_WORLD_READY"] = True
        info("🌍 WORLD READY — all required world components initialized")
    else:
        info("🌍 WORLD READY already set")

except Exception as e:
    error(f"STEP 3 failed: {e}")
    raise
