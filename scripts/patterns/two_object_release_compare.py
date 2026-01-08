# patterns/two_object_release_compare.py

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


def _make_real_instance(collection):
    instance = bpy.data.objects.new("EP_asset_instance", None)
    instance.instance_type = 'COLLECTION'
    instance.instance_collection = collection
    bpy.context.collection.objects.link(instance)

    bpy.ops.object.select_all(action='DESELECT')
    bpy.context.view_layer.objects.active = instance
    instance.select_set(True)
    bpy.ops.object.duplicates_make_real()

    bpy.data.objects.remove(instance, do_unlink=True)

    balls = [
        obj for obj in bpy.context.collection.objects
        if obj.name == "BALL"
    ]

    if not balls:
        raise RuntimeError("BALL not found after localization")

    return balls[0]


def _add_physics(obj):
    bpy.context.view_layer.objects.active = obj
    bpy.ops.rigidbody.object_add()
    obj.rigid_body.type = 'ACTIVE'
    obj.rigid_body.mass = 1.0
    obj.rigid_body.friction = 0.5
    obj.rigid_body.restitution = 0.0


def run(parameters: dict):
    """
    Pattern: two_object_release_compare (v1)
    """

    start_height = float(parameters.get("start_height", 0.8))
    offset = float(parameters.get("horizontal_offset", 0.3))

    info(
        "Pattern two_object_release_compare — "
        f"height={start_height}, offset={offset}"
    )

    asset_collection = _link_asset_collection()

    created = []

    # Left object
    left = _make_real_instance(asset_collection)
    left.name = "EP_ball_A"
    left.location = (-offset / 2, 0.0, start_height)
    _add_physics(left)
    created.append(left.name)

    # Right object
    right = _make_real_instance(asset_collection)
    right.name = "EP_ball_B"
    right.location = (offset / 2, 0.0, start_height)
    _add_physics(right)
    created.append(right.name)

    info(f"Created episode objects: {created}")

    return {
        "created_objects": created,
        "pattern": "two_object_release_compare",
        "physics": "gravity_only",
    }
