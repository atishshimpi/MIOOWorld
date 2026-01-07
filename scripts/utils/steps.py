STEPS = {
    "STEP_1_WORLD_GROUND": {
        "order": 1,
        "name": "World Ground",
        "requires": None,
        "produces": ["WORLD_GROUND"],
    },
    "STEP_2_WORLD_LIGHT": {
        "order": 2,
        "name": "World Light",
        "requires": "STEP_1_WORLD_GROUND",
        "produces": ["WORLD_SUN"],
    },
    "STEP_3_WORLD_CAMERA": {
        "order": 3,
        "name": "World Camera",
        "requires": "STEP_2_WORLD_LIGHT",
        "produces": ["WORLD_CAMERA"],
    },
    "STEP_4_WORLD_MATERIAL": {
        "order": 4,
        "name": "World Material",
        "requires": "STEP_3_WORLD_CAMERA",
        "produces": ["WORLD_GROUND_MAT"],
    },
}
