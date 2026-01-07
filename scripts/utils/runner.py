import importlib
from utils.logger import info, error

STEP_MODULES = {
    "STEP_1_WORLD_GROUND": "step1_world_ground",
    "STEP_2_WORLD_LIGHT": "step2_world_light",
    "STEP_3_WORLD_CAMERA": "step3_world_camera",
    "STEP_4_WORLD_MATERIAL": "step4_world_material",
}


def run_step(step_id: str):
    module_name = STEP_MODULES.get(step_id)

    if not module_name:
        error(f"Unknown step id: {step_id}")
        return

    try:
        info(f"Running {step_id}")
        module = importlib.import_module(module_name)
        importlib.reload(module)

    except Exception as e:
        error(f"{step_id} execution failed: {e}")
        raise
