import bpy
from utils.autosave import autosave
from utils.logger import info, warn, error

GROUND_NAME = "WORLD_GROUND"
MATERIAL_NAME = "WORLD_GROUND_MAT"

try:
    # --- Early exit if already done ---
    if bpy.context.scene.get("MIOO_LAST_COMPLETED_STEP") == "STEP_4_WORLD_MATERIAL":
        info("STEP 4 already complete — skipping")
        raise SystemExit

    # --- Validate prerequisite ---
    if bpy.context.scene.get("MIOO_LAST_COMPLETED_STEP") != "STEP_3_WORLD_CAMERA":
        raise RuntimeError(
            f"STEP 4 requires STEP_3_WORLD_CAMERA "
            f"(current: {bpy.context.scene.get('MIOO_LAST_COMPLETED_STEP')})"
        )

    ground = bpy.data.objects.get(GROUND_NAME)
    if ground is None:
        raise RuntimeError("WORLD_GROUND does not exist")

    mat = bpy.data.materials.get(MATERIAL_NAME)
    if mat is None:
        mat = bpy.data.materials.new(name=MATERIAL_NAME)
        info("Created WORLD_GROUND_MAT")

    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links
    nodes.clear()

    output = nodes.new(type="ShaderNodeOutputMaterial")
    bsdf = nodes.new(type="ShaderNodeBsdfPrincipled")

    # --- Baseline values ---
    bsdf.inputs["Base Color"].default_value = (0.8, 0.8, 0.8, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.9
    bsdf.inputs["Metallic"].default_value = 0.0

    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.0
    elif "Specular" in bsdf.inputs:
        bsdf.inputs["Specular"].default_value = 0.0
    else:
        warn("No specular input found on Principled BSDF")

    bsdf.inputs["Emission Strength"].default_value = 0.0

    links.new(bsdf.outputs["BSDF"], output.inputs["Surface"])

    if ground.data.materials:
        ground.data.materials[0] = mat
    else:
        ground.data.materials.append(mat)

    # --- Validate ---
    if ground.data.materials[0].name != MATERIAL_NAME:
        raise RuntimeError("Ground material assignment failed")

    bpy.context.scene["MIOO_LAST_COMPLETED_STEP"] = "STEP_4_WORLD_MATERIAL"
    bpy.context.scene["MIOO_STEP_4"] = "WORLD_MATERIAL_OK"

    autosave()
    info("STEP 4 complete — World material baseline established")

except SystemExit:
    pass

except Exception as e:
    error(f"STEP 4 failed: {e}")
    raise
