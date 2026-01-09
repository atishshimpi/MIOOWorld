"""
MIOO — Physics Verification
==========================

This module enforces Physics Laws by verifying that the current
scene and its objects are physically honest.

Verification never mutates state.
Verification never auto-fixes.
Verification fails fast.
"""

import bpy


# ---------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------

def verify_physics_scene(scene=None):
    """
    Verify all physics-relevant aspects of the scene.

    Raises RuntimeError on any violation.
    """
    if scene is None:
        scene = bpy.context.scene

    _verify_camera(scene)

    for obj in scene.objects:
        if _is_episode_object(obj):
            _verify_physics_object(obj)


def verify_physics_object(obj):
    """
    Verify a single physics object.
    Public for pattern-level checks.
    """
    _verify_physics_object(obj)


# ---------------------------------------------------------------------
# Object-level verification
# ---------------------------------------------------------------------

def _verify_physics_object(obj):
    # Law 2 — must be local
    if obj.library:
        raise RuntimeError(f"{obj.name}: linked object in physics")

    if obj.data and obj.data.users > 1:
        raise RuntimeError(f"{obj.name}: multi-user mesh data")

    # Law 5 — transforms must be applied
    if not _is_scale_applied(obj):
        raise RuntimeError(f"{obj.name}: unapplied scale")

    # Must have rigid body
    if not obj.rigid_body:
        raise RuntimeError(f"{obj.name}: missing rigid body")

    # Law 4 — collision shape explicit
    if obj.rigid_body.collision_shape == 'CONVEX_HULL':
        # Allowed only if volume exists
        if _is_zero_thickness(obj):
            raise RuntimeError(
                f"{obj.name}: convex hull with zero thickness"
            )

    # Law 3 — no zero-thickness ground
    if _is_ground(obj) and _is_zero_thickness(obj):
        raise RuntimeError(f"{obj.name}: ground has no volume")

    # No animation on physics objects
    if obj.animation_data:
        raise RuntimeError(f"{obj.name}: animated physics object")


# ---------------------------------------------------------------------
# Camera verification (Law 8)
# ---------------------------------------------------------------------

def _verify_camera(scene):
    cam = scene.camera
    if not cam:
        raise RuntimeError("No active camera in scene")

    if cam.animation_data:
        raise RuntimeError("Camera has animation (violates Witness mode)")

    if cam.constraints:
        raise RuntimeError("Camera has constraints (violates Witness mode)")


# ---------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------

def _is_episode_object(obj):
    return obj.name.startswith("EP_")


def _is_ground(obj):
    return "ground" in obj.name.lower()


def _is_scale_applied(obj):
    return all(abs(s - 1.0) < 1e-4 for s in obj.scale)


def _is_zero_thickness(obj):
    if not obj.data or not hasattr(obj.data, "vertices"):
        return True

    dims = obj.dimensions
    return min(dims.x, dims.y, dims.z) < 1e-4
