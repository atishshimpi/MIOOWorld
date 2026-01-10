"""
MIOO — Pattern: Two Object Release (Compare)
============================================

Physics-only pattern for Episode 02.

Creates two identical objects and releases them simultaneously
to allow the observer to infer sameness under gravity.

No comparison logic.
No interpretation.
No character involvement.
"""

import bpy
from runtime.instantiate_local import instantiate_local


# ---------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------

def run(result, parameters: dict):
    """
    Execute the two-object release pattern.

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
    x_offset = float(parameters.get("x_offset", 0.2))

    # --------------------------------------------------------------
    # Object placement (symmetric, identical)
    # --------------------------------------------------------------
    pos_a = (-x_offset, 0.0, start_height)
    pos_b = ( x_offset, 0.0, start_height)

    # --------------------------------------------------------------
    # Instantiate objects (physics-safe)
    # --------------------------------------------------------------
    obj_a = instantiate_local(
        object_type,
        new_name="EP_ball_A",
        location=pos_a,
    )

    obj_b = instantiate_local(
        object_type,
        new_name="EP_ball_B",
        location=pos_b,
    )

    # --------------------------------------------------------------
    # Ensure rigid bodies are active (no delays, no staggering)
    # --------------------------------------------------------------
    if not obj_a.rigid_body or not obj_b.rigid_body:
        raise RuntimeError("Rigid body missing on one or both objects")

    obj_a.rigid_body.type = 'ACTIVE'
    obj_b.rigid_body.type = 'ACTIVE'

    # --------------------------------------------------------------
    # Structural outcome (no interpretation)
    # --------------------------------------------------------------
    release_frame = bpy.context.scene.frame_current

    return {
        "created_objects": [obj_a.name, obj_b.name],
        "release_frame": release_frame,
        "physics": "gravity_only",
    }
