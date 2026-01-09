"""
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
    ]
    prefix = " | ".join(ctx)
    return f"[{prefix}] {msg}" if prefix else msg


# ---------------------------------------------------------------------
# Logging levels
# ---------------------------------------------------------------------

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
