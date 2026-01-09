"""
MIOO — Asset Loader (v1)
=======================

Loads source assets from .blend files and registers them
for safe runtime instantiation.

Assets are NEVER used directly for physics.
They are sources only.
"""

import bpy
import os
from utils.logger import info, diag, set_context, clear_context


# --------------------------------------------------
# Asset registry (logical_name -> asset definition)
# --------------------------------------------------

ASSET_REGISTRY = {
    "ball": {
        "file": "ball.blend",
        "object": "Ball",
    },
}


# --------------------------------------------------
# Public API
# --------------------------------------------------

def load_asset(logical_name: str):
    """
    Ensure asset is loaded into the scene.

    Returns:
        bpy.types.Object (linked, source-only)

    Raises:
        RuntimeError if asset is missing or invalid.
    """
    # --------------------------------------------------
    # Context + request
    # --------------------------------------------------
    set_context(subsystem="assets")
    info(f"Asset request received: logical_name='{logical_name}'")

    # --------------------------------------------------
    # Registry lookup
    # --------------------------------------------------
    if logical_name not in ASSET_REGISTRY:
        raise RuntimeError(f"Unknown asset '{logical_name}'")

    asset_info = ASSET_REGISTRY[logical_name]
    asset_file = asset_info["file"]
    object_name = asset_info["object"]

    diag(f"Asset registry resolved: file='{asset_file}', object='{object_name}'")

    # --------------------------------------------------
    # Path resolution
    # --------------------------------------------------
    assets_dir = _assets_directory()
    blend_path = os.path.join(assets_dir, asset_file)

    diag(f"Resolved asset path: {blend_path}")

    if not os.path.exists(blend_path):
        raise RuntimeError(f"Asset file not found: {blend_path}")

    # --------------------------------------------------
    # Already loaded check
    # --------------------------------------------------
    if object_name in bpy.data.objects:
        obj = bpy.data.objects[object_name]
        diag(
            f"Asset already loaded in scene: "
            f"name='{obj.name}', "
            f"library={'yes' if obj.library else 'no'}, "
            f"users={obj.data.users if obj.data else 'N/A'}"
        )
        return obj

    # --------------------------------------------------
    # Load from .blend file
    # --------------------------------------------------
    info(f"Loading asset from file: {asset_file}")

    with bpy.data.libraries.load(blend_path, link=False) as (data_from, data_to):
        diag(f"Objects available in asset file: {list(data_from.objects)}")

        if object_name not in data_from.objects:
            raise RuntimeError(
                f"Object '{object_name}' not found in {asset_file}"
            )

        data_to.objects = [object_name]

    # --------------------------------------------------
    # Post-load verification
    # --------------------------------------------------
    obj = bpy.data.objects.get(object_name)
    if not obj:
        raise RuntimeError(f"Failed to load asset '{logical_name}'")

    diag(
        f"Asset loaded successfully: "
        f"name='{obj.name}', "
        f"library={'yes' if obj.library else 'no'}, "
        f"users={obj.data.users if obj.data else 'N/A'}"
    )

    return obj


# --------------------------------------------------
# Helpers
# --------------------------------------------------

def _assets_directory():
    """
    Resolve absolute assets directory path.
    """
    base = os.path.dirname(__file__)
    path = os.path.abspath(os.path.join(base, "..", "assets"))

    diag(f"Assets directory resolved: {path}")

    return path
