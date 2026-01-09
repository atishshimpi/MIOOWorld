"""
Pattern: single_object_release
==============================

Releases a single object and allows gravity to act.
This pattern MUST use runtime.instantiate_local.
"""

import bpy
from utils.logger import info
from runtime.instantiate_local import instantiate_local


def run(result, parameters):
    """
    Execute the single object release pattern.

    parameters expected:
    - object_type (str): e.g. "ball"
    - start_height (float)
    """

    object_type = parameters.get("object_type", "ball")
    start_height = parameters.get("start_height", 1.0)

    # --------------------------------------------------
    # Resolve asset name (pure mapping, no Blender ops)
    # --------------------------------------------------
    if object_type == "ball":
        asset_name = "ball"
    else:
        raise RuntimeError(f"Unsupported object_type: {object_type}")

    # --------------------------------------------------
    # Instantiate physics-safe object
    # --------------------------------------------------
    obj = instantiate_local(
        asset_object_name=asset_name,
        new_name="EP_ball_01",
        location=(0.0, 0.0, start_height),
    )

    # --------------------------------------------------
    # Add rigid body (pattern responsibility)
    # --------------------------------------------------
    bpy.context.view_layer.objects.active = obj
    bpy.ops.rigidbody.object_add()
    obj.rigid_body.type = 'ACTIVE'
    obj.rigid_body.collision_shape = 'SPHERE'

    info(f"Created episode object: {obj.name}")

    # --------------------------------------------------
    # Report pattern outcome
    # --------------------------------------------------
    return {
        "created_objects": [obj.name],
        "source": "local_instance",
        "physics": "gravity_only",
    }
