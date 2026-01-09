SPEC = {
    "id": "EPISODE_01",

    "intent": {
        "title": "One Ball Falls",
        "primary_concept": "gravity",
        "novelty": "first_observation",
    },

    "curriculum": {
        "concept_tags": ["gravity"],
    },

    "pattern": {
        "name": "single_object_release",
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
            {"type": "observe", "min_seconds": 5, "max_seconds": 15},
            {"type": "end"},
        ],
    },
}
