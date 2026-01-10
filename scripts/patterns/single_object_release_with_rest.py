"""
MIOO — Pattern: Single Object Release With Rest
===============================================

Physics-only pattern for Episode 03.

Creates one object, releases it under gravity, and allows
the world to naturally bring it to rest.

No damping.
No scripted stopping.
No interpretation of rest.
"""

import bpy
from runtime.instantiate_local import instantiate_local


# ---------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------

def run(result, parameters: dict):
    """
    Execute the single-object release-with-rest pattern.

    Args:
        result (EpisodeResult): runtime result collector
        parameters (dict): pattern parameters (see contract)

    Returns:
        dict: structural outcome only
    """

    # --------------------------------------------------------------
    # Parameters (validated implicitly by contract)
    # --------------------------------------------------------------
    object_type = parameters.get("object_type", "ball")
    start_height = float(parameters.get("start_height", 0.8))

    # --------------------------------------------------------------
    # Object placement
    # --------------------------------------------------------------
    position = (0.0, 0.0, start_height)

    # --------------------------------------------------------------
    # Instantiate object (physics-safe)
    # --------------------------------------------------------------
    obj = instantiate_local(
        object_type,
        new_name="EP_ball_01",
        location=position,
    )

    # --------------------------------------------------------------
    # Ensure rigid body is active
    # --------------------------------------------------------------
    if not obj.rigid_body:
        raise RuntimeError("Rigid body missing on object")

    obj.rigid_body.type = 'ACTIVE'

    # --------------------------------------------------------------
    # Structural outcome (no interpretation)
    # --------------------------------------------------------------
    release_frame = bpy.context.scene.frame_current

    return {
        "created_objects": [obj.name],
        "release_frame": release_frame,
        "physics": "gravity_only",
        "expected_end_state": "at_rest",
    }
