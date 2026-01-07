import os
from datetime import datetime

LOG_FILE_NAME = "MIOO_pipeline.log"

try:
    import bpy
    _HAS_BPY = True
except ImportError:
    _HAS_BPY = False


def _blend_info():
    if _HAS_BPY:
        return bpy.data.filepath or "UNSAVED"
    return "NO_BLENDER"


def _last_step():
    if _HAS_BPY:
        return bpy.context.scene.get("MIOO_LAST_COMPLETED_STEP")
    return None


def _log_file_path():
    if _HAS_BPY and bpy.data.filepath:
        folder = os.path.dirname(bpy.data.filepath)
    else:
        folder = os.getcwd()

    return os.path.join(folder, LOG_FILE_NAME)


def log_header():
    header = [
        "=" * 60,
        f"[MIOO RUN] {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"Blend file: {_blend_info()}",
        f"Last step: {_last_step()}",
        "=" * 60,
    ]

    for line in header:
        print(line)

    # Write header to log file
    try:
        with open(_log_file_path(), "a", encoding="utf-8") as f:
            for line in header:
                f.write(line + "\n")
    except Exception:
        pass


def log(level: str, message: str):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    formatted = f"[{timestamp}] [{level}] {message}"

    print(formatted)

    try:
        with open(_log_file_path(), "a", encoding="utf-8") as f:
            f.write(formatted + "\n")
    except Exception:
        pass


def info(msg: str):
    log("INFO", msg)


def warn(msg: str):
    log("WARN", msg)


def error(msg: str):
    log("ERROR", msg)
