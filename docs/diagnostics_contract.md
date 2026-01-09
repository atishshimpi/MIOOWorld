# MIOO Diagnostics Contract

## Purpose

Diagnostics exist to explain **what happened**, **where**, and **why** —
without changing behavior.

Diagnostics are not tests.
Diagnostics are not fixes.
Diagnostics are not analytics.

They are observability for a physics-first creative engine.

---

## Core Principles

1. **Diagnostics never mutate state**
2. **Diagnostics never fix problems**
3. **Diagnostics never hide failures**
4. **Diagnostics must always include context**
5. **Failures must be explainable without opening Blender UI**

---

## Context Model

Every diagnostic log may include the following context keys:

- `episode` — current episode id
- `phase` — lifecycle phase (bootstrap, verify, timeline, etc.)
- `subsystem` — engine subsystem (world, physics, assets, instantiate)
- `object` — specific object under inspection (optional)

Context is set at boundaries and cleared when leaving them.

Context must never leak across subsystems.

---

## Logging Levels

### INFO
Used for:
- lifecycle milestones
- expected progress
- phase transitions

Example: World bootstrap started


---

### DIAG
Used for:
- state snapshots
- forensic inspection
- explaining why something failed

DIAG logs must describe **what is**, never **what should be**.

Example: scale=(2.0, 2.0, 2.0), mesh_users=1, rigid_body=yes


---

### ERROR
Used only when a **Physics Law or Engine Contract is violated**.

ERROR logs must:
- name the violated law (implicitly or explicitly)
- explain the failure in one sentence
- stop execution

Example: EP_ball_01: unapplied scale


---

## What Diagnostics Must NOT Do

Diagnostics must never:

- log every frame
- log Blender internals
- log floating-point noise
- replace verification logic
- introduce conditional behavior

---

## Relationship to Verification

Verification:
- decides if execution is valid
- enforces laws
- fails fast

Diagnostics:
- explain the state at the moment of failure
- provide evidence
- never decide correctness

Verification without diagnostics is blind.
Diagnostics without verification are noise.

MIOO requires both.

---

## Scope

Diagnostics are mandatory in:

- world bootstrap
- asset loading
- local instantiation
- physics verification
- timeline execution

Diagnostics are optional in:
- creative logic
- pattern internals (beyond boundaries)

---

## Final Rule

> If a failure cannot be understood by reading logs alone,
> diagnostics are insufficient.

This contract is permanent unless explicitly revised.



