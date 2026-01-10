# episodes/episode_03/spec.py

SPEC = {
    "id": "EPISODE_03",

    "intent": {
        "title": "The Ball Comes to Rest",
        "primary_concept": "rest",
        "novelty": "stillness_after_motion",
    },

    "curriculum": {
        "concept_tags": ["gravity", "collision", "rest"],
    },

    "pattern": {
        "name": "single_object_release_with_rest",
        "parameters": {
            "object_type": "ball",
            "start_height": 0.8,
        },
    },

    "runtime": {
        "curiosity_mode": "Gentle",
        "camera_role": "Witness",
        "timeline": [
            {"type": "setup"},
            {"type": "action"},
            {"type": "observe", "min_seconds": 6, "max_seconds": 18},
            {"type": "end"},
        ],
    },
}
