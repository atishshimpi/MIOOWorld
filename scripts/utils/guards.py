import bpy

def require_step(step_name: str):
    current = bpy.context.scene.get("MIOO_LAST_COMPLETED_STEP")
    if current != step_name:
        raise RuntimeError(
            f"Required step not completed: {step_name} "
            f"(current: {current})"
        )
