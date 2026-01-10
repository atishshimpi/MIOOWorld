"""
MIOO — World Bootstrap
=====================

This module establishes the physical truth of the world before
any episode logic, patterns, or objects are executed.

Physics Laws enforced here:
- Law 1: Gravity is explicit and singular
- Law 6: Physics starts at frame 1
- Law 7: Solver precision has minimum truth values
- Law 9: World-level verification is mandatory
- Law 10: Fix the world, not the object

This module must be called exactly once per episode execution.
"""

import bpy
from utils.logger import info, set_context, clear_context
from runtime.world.slope import ensure_slope, SLOPE_NAME


# ---------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------

def bootstrap_world(scene=None, strict=True):
    """
    Prepare the Blender world so physics laws cannot be violated.

    Args:
        scene (bpy.types.Scene): Scene to bootstrap. Defaults to current scene.
        strict (bool): If True, raises RuntimeError on any violation.

    Raises:
        RuntimeError: If a physics law is violated in strict mode.
    """
    if scene is None:
        scene = bpy.context.scene

    set_context(subsystem="world")
    info("World bootstrap started")

    _ensure_gravity(scene)
    _ensure_rigidbody_world(scene)
    _configure_solver(scene)
    _reset_timeline(scene)
    _reset_physics_cache(scene)

    # --------------------------------------------------
    # Episode-specific world geometry
    # --------------------------------------------------
    if scene.get("MIOO_REQUIRE_SLOPE"):
        ensure_slope()
        info("Slope required and ensured")

    if strict:
        _verify_world(scene)

    info("World bootstrap finished")
    clear_context("world")


# ---------------------------------------------------------------------
# Internal helpers (not part of public API)
# ---------------------------------------------------------------------

def _ensure_gravity(scene):
    """
    Enforce explicit gravity.
    Physics Law 1.
    """
    scene.use_gravity = True
    scene.gravity = (0.0, 0.0, -9.81)


def _ensure_rigidbody_world(scene):
    """
    Ensure a Rigid Body World exists.
    Physics Law 6 & 7 prerequisite.
    """
    if not scene.rigidbody_world:
        bpy.ops.rigidbody.world_add()


def _configure_solver(scene):
    """
    Blender 5.x manages rigid body solver precision internally.
    MIOO does not override solver parameters in 5.x.

    Physics stability is enforced via:
    - correct geometry
    - applied scale
    - locality
    """
    return


def _reset_timeline(scene):
    """
    Enforce physics start at frame 1.
    Physics Law 6.
    """
    scene.frame_start = 1
    scene.frame_current = 1


def _reset_physics_cache(scene):
    """
    Force invalidation of rigid body cache (Blender 5.x safe).
    Physics Law 6.
    """
    rbw = scene.rigidbody_world
    cache = rbw.point_cache

    # Cache invalidation by range mutation (Blender-safe)
    cache.frame_start = 1
    cache.frame_end = 2
    cache.frame_start = 1
    cache.frame_end = 250


def _verify_world(scene):
    """
    Verify world-level physics invariants.
    Physics Law 9.
    """

    # --- Gravity ---
    if not scene.use_gravity:
        raise RuntimeError(
            "Physics Law 1 violated: gravity is disabled"
        )

    if scene.gravity.z >= 0:
        raise RuntimeError(
            "Physics Law 1 violated: gravity direction is invalid"
        )

    # --- Rigid Body World ---
    if not scene.rigidbody_world:
        raise RuntimeError(
            "Physics Law violated: Rigid Body World is missing"
        )

    # --- Timeline ---
    if scene.frame_current != 1:
        raise RuntimeError(
            "Physics Law 6 violated: simulation did not start at frame 1"
        )

    # --- Slope verification (if present) ---
    slope = bpy.data.objects.get(SLOPE_NAME)
    if slope:
        if not slope.rigid_body:
            raise RuntimeError("Slope missing rigid body")

        if slope.rigid_body.type != 'PASSIVE':
            raise RuntimeError("Slope rigid body must be PASSIVE")

        if slope.rigid_body.restitution != 0.0:
            raise RuntimeError("Slope restitution must be 0.0")
