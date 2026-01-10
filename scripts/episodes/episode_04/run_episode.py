# episodes/episode_04/run_episode.py

from runtime.runtime import EpisodeRuntime
from episodes.episode_04.spec import SPEC


def run():
    runtime = EpisodeRuntime("EPISODE_04")
    return runtime.run(SPEC)
