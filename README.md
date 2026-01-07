# MIOO Blender World

This project uses **script-first architecture**.

Rules:
- Never manually tweak world objects
- Run steps in order
- World state is validated by asserts
- Scene progress stored in MIOO_* properties

Steps:
1. step1_world_ground.py
2. step2_world_light.py
3. step3_world_camera.py
