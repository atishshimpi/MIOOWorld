SPEC = {
    "id": "EPISODE_02",
    "intent": {
        "title": "Two Balls Fall Together",
        "primary_concept": "gravity",
        "novelty": "comparison"
    },
    "curriculum": {
        "concept_tags": ["gravity", "comparison"]
    },
    "pattern": {
        "name": "two_object_release_compare",
        "parameters": {
            "start_height": 0.8,
            "horizontal_offset": 0.4
        }
    },
    "runtime": {
        "curiosity_mode": "Gentle",
        "camera_role": "Witness",
        "timeline": [
            {"type": "setup"},
            {"type": "action"},
            {"type": "observe", "min_seconds": 1.0, "max_seconds": 4.0},
            {"type": "end"}
        ]
    }
}
