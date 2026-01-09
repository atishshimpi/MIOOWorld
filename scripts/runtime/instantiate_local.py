"""
MIOO — Local Object Instantiation
================================

This module enforces Physics Law 2:
- Physics objects must be local
- Mesh data must be single-user
- Scale must be applied before simulation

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

    Args:
        asset_object_name (str): Name of the source object (may be linked).
        new_name (str): Name for the instantiated object (must be unique).
        location (tuple): World-space location.
        rotation (tuple): Euler rotation (radians).
        apply_scale (bool): Whether to apply scale.
        ensure_single_user (bool): Force unique mesh data.

    Returns:
        bpy.types.Object: Local, physics-safe object.

    Raises:
        RuntimeError: If asset object is missing or instantiation fails.
    """
    src = load_asset(asset_object_name)

    if not src:
        raise RuntimeError(f"Asset object '{asset_object_name}' not found")

    # --------------------------------------------------------------
    # Duplicate object (object-level only)
    # --------------------------------------------------------------
    obj = src.copy()
    obj.data = src.data  # mesh handled explicitly below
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
    # Apply scale (critical for physics)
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
    # Final safety checks
    # --------------------------------------------------------------
    _verify_local_object(obj)

    return obj


# ---------------------------------------------------------------------
# Internal verification
# ---------------------------------------------------------------------

def _verify_local_object(obj):
    """
    Verify that object satisfies Physics Law 2.
    """
    if obj.library:
        raise RuntimeError(
            f"{obj.name}: still linked after instantiation"
        )

    if obj.data and obj.data.users > 1:
        raise RuntimeError(
            f"{obj.name}: mesh data is still multi-user"
        )
