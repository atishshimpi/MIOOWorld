"""
MIOO — World Geometry: Slope
===========================

Defines a gentle inclined plane used by Episode 04.
World-owned geometry. Never created by patterns.
"""

import bpy
from utils.logger import info, set_context, clear_context


SLOPE_NAME = "WORLD_slope_01"


def ensure_slope():
    """
    Ensure a gentle slope exists in the world.
    Safe to call multiple times.
    """

    set_context(subsystem="world")

    if SLOPE_NAME in bpy.data.objects:
        info("Slope already exists")
        clear_context("world")
        return bpy.data.objects[SLOPE_NAME]

    info("Creating slope geometry")

    # --------------------------------------------------
    # Create plane
    # --------------------------------------------------
    bpy.ops.mesh.primitive_plane_add(
        size=5,
        location=(0.0, 0.0, 0.0),
    )

    slope = bpy.context.active_object
    slope.name = SLOPE_NAME

    # --------------------------------------------------
    # Apply rotation (gentle incline)
    # --------------------------------------------------
    slope.rotation_euler = (0.15, 0.0, 0.0)  # gentle slope

    bpy.ops.object.transform_apply(
        location=False,
        rotation=True,
        scale=True,
    )

    # --------------------------------------------------
    # Add rigid body (PASSIVE)
    # --------------------------------------------------
    bpy.ops.rigidbody.object_add()
    slope.rigid_body.type = 'PASSIVE'
    slope.rigid_body.friction = 0.5
    slope.rigid_body.restitution = 0.0

    info("Slope created and configured")

    clear_context("world")
    return slope
