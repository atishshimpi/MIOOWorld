# runtime/timeline.py

from utils.logger import info


ALLOWED_EVENTS = {"setup", "action", "observe", "end"}


def execute_timeline(timeline, result):
    info("Executing timeline")

    for idx, event in enumerate(timeline):
        event_type = event.get("type")

        if event_type not in ALLOWED_EVENTS:
            result.ambiguous(f"Unknown timeline event: {event_type}")
            info(f"⚠️ Unknown event '{event_type}', skipping")
            continue

        info(f"Timeline step {idx + 1}: {event_type}")
        result.executed_timeline.append(event_type)

        # No behavior yet — this is intentional

    info("Timeline execution finished")
