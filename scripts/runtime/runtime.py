# runtime/runtime.py

from utils.logger import info, error
from utils.invariants import assert_world_initialized, assert_camera_exists
from runtime.timeline import execute_timeline
from runtime.result import EpisodeResult
from patterns.single_object_release import run as single_object_release


class EpisodeRuntime:
    def __init__(self, episode_id: str):
        self.episode_id = episode_id

    def preflight(self):
        info(f"Episode {self.episode_id} — preflight start")
        assert_world_initialized()
        assert_camera_exists()
        info("Preflight checks passed")

    def run(self, spec: dict):
        result = EpisodeResult(spec.get("id", self.episode_id))

        try:
            self.preflight()

            # --- Execute pattern ---
            pattern = spec.get("pattern", {})
            pattern_name = pattern.get("name")
            pattern_params = pattern.get("parameters", {})

            if pattern_name == "single_object_release":
                info("Executing pattern: single_object_release")
                outcome = single_object_release(pattern_params)
                info(f"Pattern outcome: {outcome}")
            else:
                info(f"No executable pattern for '{pattern_name}'")


            # --- Log intent ---
            intent = spec.get("intent", {})
            info(f"Episode '{intent.get('title')}'")
            info(f"Primary concept: {intent.get('primary_concept')}")
            info(f"Novelty: {intent.get('novelty')}")

            # --- Log curriculum (descriptive only) ---
            curriculum = spec.get("curriculum", {})
            info(f"Curriculum tags: {curriculum.get('concept_tags')}")

            # --- Log runtime plan ---
            runtime_cfg = spec.get("runtime", {})
            info(f"Curiosity mode: {runtime_cfg.get('curiosity_mode')}")
            info(f"Camera role: {runtime_cfg.get('camera_role')}")

            # --- Execute timeline ---
            timeline = runtime_cfg.get("timeline", [])
            execute_timeline(timeline, result)

            info(f"Episode {self.episode_id} completed with status: {result.status}")
            return result

        except Exception as e:
            result.fail(str(e))
            error(f"Episode {self.episode_id} failed: {e}")
            return result
