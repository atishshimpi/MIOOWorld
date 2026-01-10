# episodes/episode_03/run_episode.py

from runtime.runtime import EpisodeRuntime
from episodes.episode_03.spec import SPEC


def run():
    runtime = EpisodeRuntime("EPISODE_03")
    return runtime.run(SPEC)
