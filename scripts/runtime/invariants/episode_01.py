import bpy


def assert_episode_01(result):
    """
    Raise RuntimeError if Episode 01 invariants are violated.
    """

    # --- Identity guard ---
    if result.episode_id != "EPISODE_01":
        raise RuntimeError(
            f"Episode 01 regression invoked for {result.episode_id}"
        )

    if result.status != "success":
        raise RuntimeError("Episode 01 regression: episode did not succeed")

    # --- Ball existence ---
    ball = bpy.data.objects.get("EP_ball_01")
    if not ball:
        raise RuntimeError("Episode 01 regression: ball missing")

    # --- Ball physics ---
    if not ball.rigid_body:
        raise RuntimeError("Episode 01 regression: ball has no rigid body")

    if ball.rigid_body.type != 'ACTIVE':
        raise RuntimeError("Episode 01 regression: ball rigid body not ACTIVE")

    if ball.animation_data:
        raise RuntimeError("Episode 01 regression: ball is animated")

    # --- Ground existence ---
    ground = bpy.data.objects.get("EP_ground_01")
    if not ground:
        raise RuntimeError("Episode 01 regression: ground missing")

    if not ground.rigid_body:
        raise RuntimeError("Episode 01 regression: ground has no rigid body")

    if ground.rigid_body.type != 'PASSIVE':
        raise RuntimeError("Episode 01 regression: ground rigid body not PASSIVE")

    # --- World gravity ---
    scene = bpy.context.scene
    if not scene.use_gravity or scene.gravity.z >= 0:
        raise RuntimeError("Episode 01 regression: gravity invalid")
