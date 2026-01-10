# episodes/episode_02/spec.py

SPEC = {
    "id": "EPISODE_02",

    "intent": {
        "title": "Two Balls Fall",
        "primary_concept": "gravity_independence",
        "novelty": "simultaneity",
    },

    "curriculum": {
        "concept_tags": ["gravity", "same_outcome"],
    },

    "pattern": {
        "name": "two_object_release_compare",
        "parameters": {
            "object_type": "ball",
            "start_height": 0.8,
            "x_offset": 0.2,
        },
    },

    "runtime": {
        "curiosity_mode": "Gentle",
        "camera_role": "Witness",
        "timeline": [
            {"type": "setup"},
            {"type": "action"},
            {"type": "observe", "min_seconds": 5, "max_seconds": 15},
            {"type": "end"},
        ],
    },
}
