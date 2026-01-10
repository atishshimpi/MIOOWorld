"""
<<<<<<< HEAD
MIOO — Logger
=============

Structured logging for the MIOO engine.

Supports:
- INFO / WARN / ERROR logs
- Diagnostic logs (DIAG)
- Context stacking (world, object, pattern, etc.)
- Blender-safe and non-Blender-safe execution

Logging is observational only.
It never mutates engine state.
"""

import os
from datetime import datetime

LOG_FILE_NAME = "MIOO_pipeline.log"

# --------------------------------------------------
# Blender availability
# --------------------------------------------------

try:
    import bpy
    _HAS_BPY = True
except ImportError:
    _HAS_BPY = False


# --------------------------------------------------
# Context handling
# --------------------------------------------------

# Context is a simple stack of key/value scopes
_CONTEXT_STACK = []


def set_context(**kwargs):
    """
    Push a new logging context.

    Example:
        set_context(subsystem="world")
        set_context(object="EP_ball_01")
    """
    _CONTEXT_STACK.append(kwargs)


def clear_context(scope=None):
    """
    Pop the most recent context.

    Args:
        scope (str, optional): Ignored for now; stack-based clearing.
    """
    if _CONTEXT_STACK:
        _CONTEXT_STACK.pop()


def _format_context():
    if not _CONTEXT_STACK:
        return ""

    merged = {}
    for ctx in _CONTEXT_STACK:
        merged.update(ctx)

    return " ".join(f"{k}={v}" for k, v in merged.items())


# --------------------------------------------------
# Blender helpers
# --------------------------------------------------

def _blend_info():
    if _HAS_BPY:
        return bpy.data.filepath or "UNSAVED"
    return "NO_BLENDER"


def _last_step():
    if _HAS_BPY:
        return bpy.context.scene.get("MIOO_LAST_COMPLETED_STEP")
    return None


# --------------------------------------------------
# Log file handling
# --------------------------------------------------

def _log_file_path():
    if _HAS_BPY and bpy.data.filepath:
        folder = os.path.dirname(bpy.data.filepath)
    else:
        folder = os.getcwd()

    return os.path.join(folder, LOG_FILE_NAME)


# --------------------------------------------------
# Public logging API
# --------------------------------------------------

def log_header():
    header = [
        "=" * 60,
        f"[MIOO RUN] {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"Blend file: {_blend_info()}",
        f"Last step: {_last_step()}",
        "=" * 60,
=======
MIOO — Logger & Diagnostics
==========================

Provides structured logging with contextual diagnostics.

Logging levels:
- INFO  : lifecycle & expected progress
- DIAG  : state snapshots (forensics, no judgment)
- WARN  : suspicious but allowed situations
- ERROR : engine / physics law violations
"""

# ---------------------------------------------------------------------
# Diagnostic context
# ---------------------------------------------------------------------

CURRENT_CONTEXT = {
    "episode": None,
    "phase": None,
    "subsystem": None,
    "object": None,
}


# ---------------------------------------------------------------------
# Context management
# ---------------------------------------------------------------------

def set_context(**kwargs):
    """
    Set diagnostic context fields.

    Example:
        set_context(episode="EPISODE_01", phase="verify", subsystem="physics")
    """
    for key, value in kwargs.items():
        if key in CURRENT_CONTEXT:
            CURRENT_CONTEXT[key] = value


def clear_context(*keys):
    """
    Clear specific context fields.
    If no keys are provided, clears nothing.
    """
    for key in keys:
        if key in CURRENT_CONTEXT:
            CURRENT_CONTEXT[key] = None


def _format(msg: str) -> str:
    ctx = [
        f"{k}={v}"
        for k, v in CURRENT_CONTEXT.items()
        if v is not None
>>>>>>> main
    ]
    prefix = " | ".join(ctx)
    return f"[{prefix}] {msg}" if prefix else msg

<<<<<<< HEAD
    for line in header:
        print(line)

    try:
        with open(_log_file_path(), "a", encoding="utf-8") as f:
            for line in header:
                f.write(line + "\n")
    except Exception:
        pass
=======
>>>>>>> main

# ---------------------------------------------------------------------
# Logging levels
# ---------------------------------------------------------------------

<<<<<<< HEAD
def _log(level: str, message: str):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    context = _format_context()

    if context:
        formatted = f"[{timestamp}] [{level}] [{context}] {message}"
    else:
        formatted = f"[{timestamp}] [{level}] {message}"

    print(formatted)

    try:
        with open(_log_file_path(), "a", encoding="utf-8") as f:
            f.write(formatted + "\n")
    except Exception:
        pass


def info(msg: str):
    _log("INFO", msg)


def warn(msg: str):
    _log("WARN", msg)


def error(msg: str):
    _log("ERROR", msg)


def diag(msg: str):
    """
    Diagnostic log.

    Used for state snapshots, not judgments.
    Safe to leave enabled.
    """
    _log("DIAG", msg)
=======
def info(msg: str):
    print("[INFO]", _format(msg))


def diag(msg: str):
    """
    Diagnostic snapshot — describes state, never judgment.
    """
    print("[DIAG]", _format(msg))


def warn(msg: str):
    print("[WARN]", _format(msg))


def error(msg: str):
    print("[ERROR]", _format(msg))
>>>>>>> main
