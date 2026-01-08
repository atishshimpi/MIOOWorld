# runtime/timeline.py

import bpy
from utils.logger import info


ALLOWED_EVENTS = {"setup", "action", "observe", "end"}

SETTLE_VELOCITY_EPSILON = 0.02  # meters / second (calm threshold)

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


def _episode_objects():
    """Return all transient episode objects."""
    return [
        obj for obj in bpy.data.objects
        if obj.name.startswith("EP_") and obj.rigid_body
    ]


def _objects_are_settled(objects):
    """
    An object is settled if its linear velocity is near zero.
    """
    for obj in objects:
        v = obj.rigid_body.linear_velocity
        speed = (v.x ** 2 + v.y ** 2 + v.z ** 2) ** 0.5
        if speed > SETTLE_VELOCITY_EPSILON:
            return False
    return True


def _run_observe(min_seconds: float, max_seconds: float):
    """
    Observe phase with:
    - bounded timing
    - settle-aware exit
    - camera discipline (Witness mode)
    """

    scene = bpy.context.scene
    fps = scene.render.fps / scene.render.fps_base

    start_frame = scene.frame_current
    min_frames = int(min_seconds * fps)
    max_frames = int(max_seconds * fps)

    # --- Camera discipline (Witness mode) ---
    cam = _get_active_camera()
    _lock_camera_transform(cam)
    info("Camera locked (Witness mode)")

    info(
        f"Observe phase started "
        f"(min={min_seconds}s, max={max_seconds}s, fps={fps})"
    )

    # Start playback
    bpy.ops.screen.animation_play()

    try:
        while True:
            bpy.context.view_layer.update()
            current_frame = scene.frame_current
            elapsed_frames = current_frame - start_frame

            # --- Hard stop ---
            if elapsed_frames >= max_frames:
                info("Observe phase reached max duration")
                break

            # --- Settle-aware exit (only after min time) ---
            if elapsed_frames >= min_frames:
                ep_objects = _episode_objects()
                if ep_objects and _objects_are_settled(ep_objects):
                    info("Observe phase ended early — objects settled")
                    break

            # Allow UI redraw (prevents freezing)
            bpy.ops.wm.redraw_timer(type='DRAW_WIN_SWAP', iterations=1)

    finally:
        # Always stop playback + unlock camera
        bpy.ops.screen.animation_play()
        _unlock_camera_transform(cam)
        info("Camera unlocked")
        info("Observe phase finished")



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
            outcome = pattern_callable(pattern_params or {})
            info(f"Pattern outcome: {outcome}")

        elif event_type == "observe":
            min_s = float(event.get("min_seconds", 0))
            max_s = float(event.get("max_seconds", min_s))
            _run_observe(min_s, max_s)

    info("Timeline execution finished")
