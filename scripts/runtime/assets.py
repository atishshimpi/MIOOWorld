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
from utils.logger import info


# --------------------------------------------------
# Asset registry (logical_name -> object_name)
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
    if logical_name not in ASSET_REGISTRY:
        raise RuntimeError(f"Unknown asset '{logical_name}'")

    asset_info = ASSET_REGISTRY[logical_name]
    asset_file = asset_info["file"]
    object_name = asset_info["object"]

    assets_dir = _assets_directory()
    blend_path = os.path.join(assets_dir, asset_file)

    if not os.path.exists(blend_path):
        raise RuntimeError(f"Asset file not found: {blend_path}")

    # Already loaded?
    if object_name in bpy.data.objects:
        return bpy.data.objects[object_name]

    info(f"Loading asset '{logical_name}' from {blend_path}")

    with bpy.data.libraries.load(blend_path, link=False) as (data_from, data_to):
        if object_name not in data_from.objects:
            raise RuntimeError(
                f"Object '{object_name}' not found in {asset_file}"
            )
        data_to.objects = [object_name]

    obj = bpy.data.objects.get(object_name)
    if not obj:
        raise RuntimeError(f"Failed to load asset '{logical_name}'")

    return obj


# --------------------------------------------------
# Helpers
# --------------------------------------------------

def _assets_directory():
    """
    Resolve absolute assets directory path.
    """
    base = os.path.dirname(__file__)
    return os.path.abspath(os.path.join(base, "..", "assets"))
