"""
MIOO — Local Object Instantiation
================================

This module enforces Physics Law 2:
- Physics objects must be local
- Mesh data must be single-user
- Scale must be applied before simulation
- Physics components must be copied from assets

All patterns MUST use this function.
Direct asset linking or duplication is forbidden.
"""

import bpy
from utils.logger import info
from runtime.assets import load_asset


# ---------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------

def instantiate_local(
    asset_object_name: str,
    *,
    new_name: str,
    location=(0.0, 0.0, 0.0),
    rotation=(0.0, 0.0, 0.0),
    apply_scale: bool = True,
    ensure_single_user: bool = True,
):
    """
    Create a local, physics-safe instance from a source asset object.
    """

    src = load_asset(asset_object_name)
    if not src:
        raise RuntimeError(f"Asset object '{asset_object_name}' not found")

    # --------------------------------------------------------------
    # Duplicate object (object-level only)
    # --------------------------------------------------------------
    obj = src.copy()
    obj.data = src.data
    obj.name = new_name
    bpy.context.scene.collection.objects.link(obj)

    # --------------------------------------------------------------
    # Break library link if present
    # --------------------------------------------------------------
    if obj.library:
        bpy.context.view_layer.objects.active = obj
        obj.select_set(True)
        bpy.ops.object.make_local(type='ALL')
        obj.select_set(False)
        info(f"{new_name}: library link broken")

    # --------------------------------------------------------------
    # Force single-user mesh data
    # --------------------------------------------------------------
    if ensure_single_user and obj.data:
        obj.data = obj.data.copy()
        info(f"{new_name}: mesh data made single-user")

    # --------------------------------------------------------------
    # Set transform
    # --------------------------------------------------------------
    obj.location = location
    obj.rotation_euler = rotation

    # --------------------------------------------------------------
    # Apply scale (CRITICAL for physics)
    # --------------------------------------------------------------
    if apply_scale:
        bpy.context.view_layer.objects.active = obj
        obj.select_set(True)
        bpy.ops.object.transform_apply(
            location=False,
            rotation=False,
            scale=True
        )
        obj.select_set(False)
        info(f"{new_name}: scale applied")

    # --------------------------------------------------------------
    # Copy rigid body from asset (if present)
    # --------------------------------------------------------------
    _copy_rigid_body(src, obj)

    # --------------------------------------------------------------
    # Final safety checks
    # --------------------------------------------------------------
    _verify_local_object(obj, src)

    return obj


# ---------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------

def _copy_rigid_body(src, dst):
    """
    Copy rigid body settings from source object to destination object.
    """
    if not src.rigid_body:
        return

    bpy.context.view_layer.objects.active = dst
    dst.select_set(True)

    bpy.ops.rigidbody.object_add()

    src_rb = src.rigid_body
    dst_rb = dst.rigid_body

    dst_rb.type = src_rb.type
    dst_rb.mass = src_rb.mass
    dst_rb.collision_shape = src_rb.collision_shape
    dst_rb.friction = src_rb.friction
    dst_rb.restitution = src_rb.restitution
    dst_rb.linear_damping = src_rb.linear_damping
    dst_rb.angular_damping = src_rb.angular_damping

    dst.select_set(False)

    info(f"{dst.name}: rigid body copied from asset")


def _verify_local_object(obj, src):
    """
    Verify that object satisfies Physics Law 2 and physics integrity.
    """

    if obj.library:
        raise RuntimeError(
            f"{obj.name}: still linked after instantiation"
        )

    if obj.data and obj.data.users > 1:
        raise RuntimeError(
            f"{obj.name}: mesh data is still multi-user"
        )

    # Physics integrity
    if src.rigid_body and not obj.rigid_body:
        raise RuntimeError(
            f"{obj.name}: asset had rigid body but instance does not"
        )
