# episodes/episode_02/run_episode.py

from runtime.runtime import EpisodeRuntime
from episodes.episode_02.spec import SPEC


def run():
    runtime = EpisodeRuntime("EPISODE_02")
    return runtime.run(SPEC)
