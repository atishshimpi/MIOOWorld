# episodes/episode_01/spec.py

EPISODE_SPEC = {
    "id": "EP001",
    "version": "1.1",

    "intent": {
        "title": "One Ball Falls",
        "summary": "A single object is released and allowed to fall freely.",
        "primary_concept": "gravity",
        "secondary_concepts": [],
        "novelty": "first_observation",
    },

    "curriculum": {
        "concept_tags": ["gravity"],
        "skill_tags": ["observe"],
        "assumptions": ["object_permanence"],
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

    "pattern": {
        "name": "single_object_release",
        "parameters": {
            "object_type": "ball",
            "start_height": 0.8,
            "material": "wood",
        },
    },
}
