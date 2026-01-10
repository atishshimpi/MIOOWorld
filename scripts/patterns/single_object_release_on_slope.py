"""
MIOO — Pattern: Single Object Release on Slope
==============================================

Physics-only pattern for Episode 04.

Releases one object so gravity + slope geometry
naturally produce rolling motion.

No force.
No torque.
No interpretation.
"""

import bpy
from runtime.instantiate_local import instantiate_local


def run(result, parameters: dict):
    """
    Execute the single-object release-on-slope pattern.
    """

    object_type = parameters.get("object_type", "ball")
    start_height = float(parameters.get("start_height", 0.8))

    # --------------------------------------------------
    # Place object above slope
    # --------------------------------------------------
    position = (0.0, -1.0, start_height)

    obj = instantiate_local(
        object_type,
        new_name="EP_ball_01",
        location=position,
    )

    if not obj.rigid_body:
        raise RuntimeError("Rigid body missing on object")

    obj.rigid_body.type = 'ACTIVE'

    release_frame = bpy.context.scene.frame_current

    return {
        "created_objects": [obj.name],
        "release_frame": release_frame,
        "physics": "gravity_only",
        "expected_motion": "rolling_due_to_slope",
    }
