# runtime/result.py

class EpisodeResult:
    def __init__(self, episode_id: str):
        self.episode_id = episode_id
        self.status = "success"   # success | failed | ambiguous
        self.notes = []
        self.executed_timeline = []

    def fail(self, reason: str):
        self.status = "failed"
        self.notes.append(reason)

    def ambiguous(self, reason: str):
        self.status = "ambiguous"
        self.notes.append(reason)
