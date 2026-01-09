"""
MIOO — World Bootstrap
=====================

This module establishes the physical truth of the world before
any episode logic, patterns, or objects are executed.

Physics Laws enforced here:
- Law 1: Gravity is explicit and singular
- Law 6: Physics starts at frame 1
- Law 7: Solver precision is engine-managed (Blender 5.x)
- Law 9: World-level verification is mandatory
- Law 10: Fix the world, not the object

This module must be called exactly once per episode execution.
"""

import bpy
from utils.logger import info, diag, set_context, clear_context


# ---------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------

def bootstrap_world(scene=None, strict=True):
    if scene is None:
        scene = bpy.context.scene

    # --------------------------------------------------------------
    # Context
    # --------------------------------------------------------------
    set_context(phase="bootstrap", subsystem="world")
    info("World bootstrap started")

    # --------------------------------------------------------------
    # Gravity
    # --------------------------------------------------------------
    _ensure_gravity(scene)
    diag(f"gravity={tuple(scene.gravity)}, enabled={scene.use_gravity}")

    # --------------------------------------------------------------
    # Rigid body world
    # --------------------------------------------------------------
    _ensure_rigidbody_world(scene)
    diag(f"rigid_body_world={'yes' if scene.rigidbody_world else 'no'}")

    # --------------------------------------------------------------
    # Solver (Blender-managed in 5.x)
    # --------------------------------------------------------------
    _configure_solver(scene)
    info("Solver configuration complete (Blender-managed)")
    diag("solver_override=none (trusted Blender 5.x solver)")

    # --------------------------------------------------------------
    # Timeline & cache
    # --------------------------------------------------------------
    _reset_timeline(scene)
    diag(f"frame_start={scene.frame_start}, frame_current={scene.frame_current}")

    _reset_physics_cache(scene)
    info("Physics cache reset")

    # --------------------------------------------------------------
    # World verification
    # --------------------------------------------------------------
    if strict:
        _verify_world(scene)

    info("World bootstrap finished")

    # --------------------------------------------------------------
    # Context cleanup
    # --------------------------------------------------------------
    clear_context("phase", "subsystem")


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
        diag("Rigid Body World missing — creating new one")
        bpy.ops.rigidbody.world_add()
        diag("Rigid Body World created")


def _configure_solver(scene):
    """
    Blender 5.x manages rigid body solver precision internally.
    MIOO does not override solver parameters in 5.x.
    Physics stability is enforced via geometry, scale, and locality.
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
    if not rbw:
        raise RuntimeError(
            "Physics Law violated: cannot reset cache without Rigid Body World"
        )

    cache = rbw.point_cache

    # Cache invalidation by range mutation
    cache.frame_start = 1
    cache.frame_end = 2
    cache.frame_start = 1
    cache.frame_end = 250


def _verify_world(scene):
    """
    Verify world-level physics invariants.
    Physics Law 9.
    """
    diag(
        f"Verifying world: "
        f"use_gravity={scene.use_gravity}, "
        f"gravity_z={scene.gravity.z}, "
        f"frame_current={scene.frame_current}, "
        f"rigid_body_world={'yes' if scene.rigidbody_world else 'no'}"
    )

    if not scene.use_gravity:
        raise RuntimeError(
            "Physics Law 1 violated: gravity is disabled"
        )

    if scene.gravity.z >= 0:
        raise RuntimeError(
            "Physics Law 1 violated: gravity direction is invalid"
        )

    if not scene.rigidbody_world:
        raise RuntimeError(
            "Physics Law violated: Rigid Body World is missing"
        )

    if scene.frame_current != 1:
        raise RuntimeError(
            "Physics Law 6 violated: simulation did not start at frame 1"
        )
