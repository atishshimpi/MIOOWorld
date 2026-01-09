"""
Pattern: two_object_release_compare
==================================

Releases two objects simultaneously for visual comparison.
All objects MUST be instantiated via runtime.instantiate_local.
"""

import bpy
from utils.logger import info
from runtime.instantiate_local import instantiate_local


def run(result, parameters):
    """
    parameters expected:
    - object_type (str): e.g. "ball"
    - start_height (float)
    - horizontal_offset (float)
    """

    object_type = parameters.get("object_type", "ball")
    start_height = parameters.get("start_height", 1.0)
    offset = parameters.get("horizontal_offset", 0.6)

    # --------------------------------------------------
    # Resolve asset name (pure mapping)
    # --------------------------------------------------
    if object_type == "ball":
        asset_name = "ball"
        collision_shape = 'SPHERE'
    else:
        raise RuntimeError(f"Unsupported object_type: {object_type}")

    # --------------------------------------------------
    # Instantiate first object
    # --------------------------------------------------
    obj_a = instantiate_local(
        asset_object_name=asset_name,
        new_name="EP_obj_A",
        location=(-offset / 2, 0.0, start_height),
    )

    # --------------------------------------------------
    # Instantiate second object
    # --------------------------------------------------
    obj_b = instantiate_local(
        asset_object_name=asset_name,
        new_name="EP_obj_B",
        location=(offset / 2, 0.0, start_height),
    )

    # --------------------------------------------------
    # Add rigid bodies (pattern responsibility)
    # --------------------------------------------------
    for obj in (obj_a, obj_b):
        bpy.context.view_layer.objects.active = obj
        bpy.ops.rigidbody.object_add()
        obj.rigid_body.type = 'ACTIVE'
        obj.rigid_body.collision_shape = collision_shape

    info(f"Created comparison objects: {obj_a.name}, {obj_b.name}")

    # --------------------------------------------------
    # Report pattern outcome
    # --------------------------------------------------
    return {
        "created_objects": [obj_a.name, obj_b.name],
        "comparison": True,
        "physics": "gravity_only",
    }
