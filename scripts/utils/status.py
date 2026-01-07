import bpy
from utils.steps import STEPS
from utils.logger import info


def print_pipeline_status():
    info("MIOO Pipeline Status")

    current = bpy.context.scene.get("MIOO_LAST_COMPLETED_STEP")

    for step_id, meta in sorted(STEPS.items(), key=lambda x: x[1]["order"]):
        if step_id == current:
            marker = "✅"
        elif meta["requires"] == current:
            marker = "➡️"
        else:
            marker = "•"

        info(f"{marker} {meta['order']}. {meta['name']} ({step_id})")

    info(f"Current step: {current}")
