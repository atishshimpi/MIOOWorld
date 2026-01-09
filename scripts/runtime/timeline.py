# runtime/timeline.py

import bpy
from utils.logger import info


ALLOWED_EVENTS = {"setup", "action", "observe", "end"}

SETTLE_VELOCITY_EPSILON = 0.05  # meters / second (calm threshold)

# --- Camera discipline helpers ---

def _get_active_camera():
    cam = bpy.context.scene.camera
    if cam is None:
        raise RuntimeError("No active camera set for the scene")
    return cam


def _lock_camera_transform(cam):
    cam.lock_location = (True, True, True)
    cam.lock_rotation = (True, True, True)
    cam.lock_scale = (True, True, True)


def _unlock_camera_transform(cam):
    cam.lock_location = (False, False, False)
    cam.lock_rotation = (False, False, False)
    cam.lock_scale = (False, False, False)

def _run_observe(min_seconds: float, max_seconds: float):
    """
    SAFE observe:
    - manual frame stepping
    - hard time bounds
    - no physics velocity access
    - no Blender UI operators
    """

    scene = bpy.context.scene
    fps = scene.render.fps / scene.render.fps_base

    start_frame = scene.frame_current
    min_frames = int(min_seconds * fps)
    max_frames = int(max_seconds * fps)

    cam = _get_active_camera()
    _lock_camera_transform(cam)
    info("Camera locked (Witness mode)")

    info(
        f"Observe started (min={min_seconds}s, max={max_seconds}s, fps={fps})"
    )

    try:
        for i in range(max_frames):
            scene.frame_set(start_frame + i)
            bpy.context.view_layer.update()

            if i % int(fps) == 0:
                info(f"Observe progress: {i}/{max_frames} frames")

            # Optional early exit AFTER min time
            if i >= min_frames:
                # future hooks can go here (sound cue, stillness heuristic)
                pass

        info("Observe reached max duration (hard stop)")

    finally:
        _unlock_camera_transform(cam)
        info("Camera unlocked")
        info("Observe finished")

def execute_timeline(timeline, result, pattern_callable=None, pattern_params=None):
    info("Executing timeline")

    for idx, event in enumerate(timeline):
        event_type = event.get("type")

        if event_type not in ALLOWED_EVENTS:
            result.ambiguous(f"Unknown timeline event: {event_type}")
            info(f"⚠️ Unknown event '{event_type}', skipping")
            continue

        info(f"Timeline step {idx + 1}: {event_type}")
        result.executed_timeline.append(event_type)

        if event_type == "action" and pattern_callable:
            info("Timeline action → executing pattern")
            outcome = pattern_callable(result, pattern_params or {})
            info(f"Pattern outcome: {outcome}")

        elif event_type == "observe":
            min_s = float(event.get("min_seconds", 0))
            max_s = float(event.get("max_seconds", min_s))
            _run_observe(min_s, max_s)

    info("Timeline execution finished")
