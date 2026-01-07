# patterns/single_object_release.py

import bpy
from utils.logger import info, error


def run(parameters: dict):
    """
    Pattern: single_object_release (v1)

    Expected parameters:
    - object_type (str): e.g. "ball"
    - start_height (float): meters above ground
    - material (str): descriptive only (not enforced yet)
    """

    object_type = parameters.get("object_type")
    start_height = parameters.get("start_height", 0.5)

    if object_type is None:
        raise RuntimeError("Pattern single_object_release requires 'object_type'")

    info(f"Pattern single_object_release — object={object_type}, height={start_height}")

    # --- Create transient object ---
    name = f"EP_{object_type}_01"

    mesh = bpy.data.meshes.new(name)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)

    # Simple placeholder geometry (sphere)
    bpy.ops.object.select_all(action='DESELECT')
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)

    bpy.ops.mesh.primitive_uv_sphere_add(
        radius=0.1,
        location=(0.0, 0.0, start_height),
    )

    created = bpy.context.active_object
    created.name = name

    # --- Physics (very basic) ---
    bpy.ops.rigidbody.object_add()
    created.rigid_body.type = 'ACTIVE'
    created.rigid_body.mass = 1.0
    created.rigid_body.friction = 0.5
    created.rigid_body.restitution = 0.0

    info(f"Created episode object: {name}")

    return {
        "created_objects": [name],
        "physics": "gravity_only",
    }
