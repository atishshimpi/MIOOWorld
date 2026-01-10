# episodes/episode_04/spec.py

SPEC = {
    "id": "EPISODE_04",

    "intent": {
        "title": "The Ball Rolls",
        "primary_concept": "continuity_of_motion",
        "novelty": "direction_due_to_shape",
    },

    "curriculum": {
        "concept_tags": ["gravity", "slope", "rolling"],
    },

    "pattern": {
        "name": "single_object_release_on_slope",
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
            {"type": "observe", "min_seconds": 8, "max_seconds": 20},
            {"type": "end"},
        ],
    },
}
