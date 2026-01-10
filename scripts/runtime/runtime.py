import bpy
from utils.logger import info, error
from utils.invariants import assert_world_initialized, assert_camera_exists
from runtime.timeline import execute_timeline
from runtime.result import EpisodeResult
from runtime.world.bootstrap import bootstrap_world
from runtime.verify.physics import verify_physics_scene


# ======================================================
# Episode cleanup (CRITICAL)
# ======================================================

def cleanup_episode_objects():
    removed = []
    for obj in list(bpy.data.objects):
        if obj.name.startswith("EP_"):
            removed.append(obj.name)
            bpy.data.objects.remove(obj, do_unlink=True)

    if removed:
        info(f"Cleaned previous episode objects: {removed}")


# ======================================================
# Episode Runtime
# ======================================================

class EpisodeRuntime:
    def __init__(self, episode_id: str):
        self.episode_id = episode_id

    def preflight(self):
        info(f"Episode {self.episode_id} — preflight start")

        # World + camera must already be valid
        assert_world_initialized()
        assert_camera_exists()

        # 🔥 ALWAYS start from a clean episode state
        cleanup_episode_objects()

        info("Preflight checks passed")

    def run(self, spec: dict):
        result = EpisodeResult(spec.get("id", self.episode_id))

        try:
            # ==================================================
            # 🔒 WORLD BOOTSTRAP (HARD GATE)
            # ==================================================
            bootstrap_world(
                scene=bpy.context.scene,
                strict=True
            )

            # ==================================================
            # PRE-FLIGHT
            # ==================================================
            self.preflight()

            # --- Intent ---
            intent = spec.get("intent", {})
            info(f"Episode '{intent.get('title')}'")
            info(f"Primary concept: {intent.get('primary_concept')}")
            info(f"Novelty: {intent.get('novelty')}")

            # --- Curriculum ---
            curriculum = spec.get("curriculum", {})
            info(f"Curriculum tags: {curriculum.get('concept_tags')}")

            # --- Runtime config ---
            runtime_cfg = spec.get("runtime", {})
            info(f"Curiosity mode: {runtime_cfg.get('curiosity_mode')}")
            info(f"Camera role: {runtime_cfg.get('camera_role')}")

            # --- Pattern resolution ---
            pattern = spec.get("pattern", {})
            pattern_name = pattern.get("name")
            pattern_params = pattern.get("parameters", {})

            pattern_callable = None

            if pattern_name == "single_object_release":
                from patterns.single_object_release import run as pattern_callable
                info("Pattern resolved: single_object_release")

            elif pattern_name == "two_object_release_compare":
                from patterns.two_object_release_compare import run as pattern_callable
                info("Pattern resolved: two_object_release_compare")

            elif pattern_name == "single_object_release_on_slope":
                from patterns.single_object_release_on_slope import run as pattern_callable
                info("Pattern resolved: single_object_release_on_slope")

            elif pattern_name == "single_object_release_with_rest":
                from patterns.single_object_release_with_rest import run as pattern_callable
                info("Pattern resolved: single_object_release_with_rest")

            else:
                info(f"No executable pattern for '{pattern_name}'")

            # ==================================================
            # 🔒 PHYSICS VERIFICATION (HARD GATE)
            # ==================================================
            verify_physics_scene(bpy.context.scene)

            # ==================================================
            # EXECUTE TIMELINE
            # ==================================================
            timeline = runtime_cfg.get("timeline", [])
            execute_timeline(
                timeline,
                result,
                pattern_callable=pattern_callable,
                pattern_params=pattern_params,
            )

            info(f"Episode {self.episode_id} completed with status: {result.status}")
            return result

        except Exception as e:
            result.fail(str(e))
            error(f"Episode {self.episode_id} failed: {e}")
            return result
