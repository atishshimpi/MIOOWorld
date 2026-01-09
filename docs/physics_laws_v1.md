## MIOO Physics Laws v1

**Status:** LOCKED
**Scope:** All episodes unless explicitly overridden
**Audience:** Runtime, patterns, verification, future contributors (including AI)

---

### LAW 1 — Gravity Is the Only Default Force

* The world gravity must be explicitly defined (Z = -9.81).
* No other forces (wind, turbulence, constraints) are allowed unless declared in the episode spec.
* Silent forces are forbidden.

**Enforcement:**
`runtime.world.bootstrap()`

---

### LAW 2 — Physics Objects Must Be Local

* Linked or library assets are **sources only**.
* Any object that participates in physics **must be instantiated as a local object with local mesh data**.
* Multi-user meshes are forbidden for simulation.

**Reason:**
Physics engines cannot truthfully simulate shared or protected data.

**Enforcement:**
`runtime.instantiate_local(asset_id)`

---

### LAW 3 — Collision Geometry Must Have Volume

* Zero-thickness geometry (planes) is forbidden for collision.
* All collision surfaces must have physical thickness.
* “Ground” is always volumetric.

**Reason:**
Physics engines require volume; surfaces are visual illusions.

**Enforcement:**
Pattern-level constraint (`ground` pattern cannot emit planes)

---

### LAW 4 — Visual Geometry ≠ Collision Geometry

* Collision shape must be explicitly set.
* Defaults are not trusted.
* Stable primitives (Sphere, Box) are preferred over Convex Hull or Mesh unless necessary.

**Enforcement:**
`runtime.verify.collision_shapes()`

---

### LAW 5 — Transforms Must Be Applied Before Simulation

* Scale must be applied to all physics objects.
* Physics operates on applied transforms, not visual transforms.
* Simulation on unapplied scale is invalid.

**Enforcement:**
`runtime.verify.applied_transforms()`

---

### LAW 6 — Physics Starts at Frame 1

* Simulation must always start from frame 1.
* Mid-timeline starts are forbidden.
* Cache must be clean before execution.

**Reason:**
Physics is stateful; starting mid-time breaks reality.

**Enforcement:**
`runtime.world.reset_cache()`

---

### LAW 7 — Solver Precision Is a Truth Parameter

* Steps per second and solver iterations are not “performance tweaks”.
* They define how faithfully reality is approximated.
* Minimum precision is defined by the runtime, not by episodes.

**Enforcement:**
`runtime.world.configure_solver()`

---

### LAW 8 — Observation Does Not Affect Physics

* Cameras, observers, and timelines must never influence physics.
* No camera-follow constraints in physics episodes.
* Witness mode is passive by definition.

**Enforcement:**
`runtime.verify.camera_witness()`

---

### LAW 9 — Verification Is Mandatory

* Any rule that can be checked **must** be checked.
* If verification fails, the episode must not proceed.
* Visual correctness does not override physical correctness.

**Enforcement:**
`runtime.verify.*`

---

### LAW 10 — Fix the World, Not the Object

* If physics behaves incorrectly, the environment is wrong.
* Per-object hacks are forbidden.
* The correct fix always generalizes.