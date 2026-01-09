import bpy


def assert_world_initialized():
    if not bpy.context.scene.get("MIOO_WORLD_READY"):
        raise RuntimeError(
            "World is not ready. "
            "Open MIOO_Base.blend and initialize the world first."
        )


def assert_camera_exists():
    cameras = [obj for obj in bpy.data.objects if obj.type == 'CAMERA']
    if not cameras:
        raise RuntimeError("No camera found in the scene")
