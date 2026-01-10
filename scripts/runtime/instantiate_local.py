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
from runtime.assets import load_asset
from utils.logger import info, diag, set_context, clear_context
from utils.logger import info, diag, set_context, clear_context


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
        asset_object_name (str): Logical asset name (from asset registry).
        asset_object_name (str): Logical asset name (from asset registry).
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

    # --------------------------------------------------------------
    # Entry context
    # --------------------------------------------------------------
    set_context(subsystem="instantiate")
    info(f"Instantiate requested: asset='{asset_object_name}', new_name='{new_name}'")

    # --------------------------------------------------------------
    # Load source asset
    # --------------------------------------------------------------

    # --------------------------------------------------------------
    # Entry context
    # --------------------------------------------------------------
    set_context(subsystem="instantiate")
    info(f"Instantiate requested: asset='{asset_object_name}', new_name='{new_name}'")

    # --------------------------------------------------------------
    # Load source asset
    # --------------------------------------------------------------
    src = load_asset(asset_object_name)
    if not src:
        raise RuntimeError(f"Asset object '{asset_object_name}' not found")

    diag(
        f"Source asset loaded: "
        f"name='{src.name}', "
        f"library={'yes' if src.library else 'no'}, "
        f"mesh_users={src.data.users if src.data else 'N/A'}"
    )

    diag(
        f"Source asset loaded: "
        f"name='{src.name}', "
        f"library={'yes' if src.library else 'no'}, "
        f"mesh_users={src.data.users if src.data else 'N/A'}"
    )

    # --------------------------------------------------------------
    # Duplicate object (object-level only)
    # --------------------------------------------------------------
    obj = src.copy()
    obj.data = src.data
    obj.data = src.data
    obj.name = new_name
    bpy.context.scene.collection.objects.link(obj)

    # Attach object context as soon as name exists
    set_context(object=new_name)

    diag(
        f"After duplication: "
        f"obj_data_is_src_data={'yes' if obj.data is src.data else 'no'}"
    )

    # Attach object context as soon as name exists
    set_context(object=new_name)

    diag(
        f"After duplication: "
        f"obj_data_is_src_data={'yes' if obj.data is src.data else 'no'}"
    )

    # --------------------------------------------------------------
    # Break library link if present
    # --------------------------------------------------------------
    if obj.library:
        bpy.context.view_layer.objects.active = obj
        obj.select_set(True)
        bpy.ops.object.make_local(type='ALL')
        obj.select_set(False)
        info(f"{new_name}: library link broken")

    diag(
        f"Duplicated object linked: "
        f"library={'yes' if obj.library else 'no'}, "
        f"mesh_users={obj.data.users if obj.data else 'N/A'}"
    )

    diag(
        f"Duplicated object linked: "
        f"library={'yes' if obj.library else 'no'}, "
        f"mesh_users={obj.data.users if obj.data else 'N/A'}"
    )

    # --------------------------------------------------------------
    # Force single-user mesh data
    # --------------------------------------------------------------
    if ensure_single_user and obj.data:
        obj.data = obj.data.copy()
        diag(f"{new_name}: mesh data copied for single-user safety")

    diag(f"Mesh users after enforcement: {obj.data.users if obj.data else 'N/A'}")
        diag(f"{new_name}: mesh data copied for single-user safety")

    diag(f"Mesh users after enforcement: {obj.data.users if obj.data else 'N/A'}")

    # --------------------------------------------------------------
    # Set transform
    # --------------------------------------------------------------
    obj.location = location
    obj.rotation_euler = rotation

    diag(f"Pre-apply scale: {tuple(round(s, 3) for s in obj.scale)}")

    diag(f"Pre-apply scale: {tuple(round(s, 3) for s in obj.scale)}")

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

    diag(f"Post-apply scale: {tuple(round(s, 3) for s in obj.scale)}")

    # --------------------------------------------------------------
    # Copy rigid body from asset (if present)
    # --------------------------------------------------------------
    _copy_rigid_body(src, obj)

    # --------------------------------------------------------------
    # Final safety checks
    # --------------------------------------------------------------
    _verify_local_object(obj, src)

    diag(
        f"Final instance ready: "
        f"local={'yes' if not obj.library else 'no'}, "
        f"mesh_users={obj.data.users if obj.data else 'N/A'}"
    )

    # --------------------------------------------------------------
    # Context cleanup
    # --------------------------------------------------------------
    clear_context("object", "subsystem")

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

    # Asset had rigid body but instance does not
    if src.rigid_body and not obj.rigid_body:
        raise RuntimeError(
            f"{obj.name}: asset had rigid body but instance does not"
        )

    # Scale must be fully applied for physics correctness
    if tuple(round(s, 6) for s in obj.scale) != (1.0, 1.0, 1.0):
        raise RuntimeError(
            f"{obj.name}: scale not applied (scale={tuple(obj.scale)})"
        )
