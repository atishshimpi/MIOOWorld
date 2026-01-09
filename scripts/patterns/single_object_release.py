# patterns/single_object_release.py

import bpy
from utils.logger import info

ASSET_PATH = r"C:\MIOO_Blender\assets\props\ball.blend"
COLLECTION_NAME = "PROP_ball"


def _link_asset_collection():
    if COLLECTION_NAME in bpy.data.collections:
        return bpy.data.collections[COLLECTION_NAME]

    with bpy.data.libraries.load(ASSET_PATH, link=True) as (data_from, data_to):
        if COLLECTION_NAME not in data_from.collections:
            raise RuntimeError("PROP_ball collection not found in asset file")
        data_to.collections = [COLLECTION_NAME]

    return bpy.data.collections[COLLECTION_NAME]


def run(parameters: dict):
    """
    Pattern: single_object_release (asset-based v1)
    """
    existing = [o.name for o in bpy.data.objects if o.name.startswith("EP_")]
    if existing:
        raise RuntimeError(
            f"Episode objects already exist at pattern start: {existing}"
        )

    object_type = parameters.get("object_type", "ball")
    start_height = parameters.get("start_height", 0.5)

    info(f"Pattern single_object_release — using asset '{object_type}'")

    # 1️⃣ Link asset collection
    asset_collection = _link_asset_collection()

    # 2️⃣ Create collection instance
    instance = bpy.data.objects.new("EP_asset_instance", None)
    instance.instance_type = 'COLLECTION'
    instance.instance_collection = asset_collection
    bpy.context.collection.objects.link(instance)

    # 3️⃣ Make instance real (local copy)
    bpy.ops.object.select_all(action='DESELECT')
    bpy.context.view_layer.objects.active = instance
    instance.select_set(True)
    bpy.ops.object.duplicates_make_real()

    bpy.data.objects.remove(instance, do_unlink=True)

    # 4️⃣ Find the real BALL object
    candidates = [
        obj for obj in bpy.context.collection.objects
        if obj.name == "BALL"
    ]

    if not candidates:
        raise RuntimeError("BALL object not found after asset localization")

    ball = candidates[0]
    ball.name = "EP_ball_01"
    ball.location.z = start_height

    # 5️⃣ Add physics
    bpy.context.view_layer.objects.active = ball
    bpy.ops.rigidbody.object_add()
    ball.rigid_body.type = 'ACTIVE'
    ball.rigid_body.mass = 1.0
    ball.rigid_body.friction = 0.5
    ball.rigid_body.restitution = 0.0

    info(f"Created episode object: {ball.name}")

    return {
        "created_objects": [ball.name],
        "source": "linked_asset",
        "physics": "gravity_only",
    }
