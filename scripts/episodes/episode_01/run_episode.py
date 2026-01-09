from runtime.runtime import EpisodeRuntime
from episodes.episode_01.spec import SPEC


def run():
    runtime = EpisodeRuntime("EPISODE_01")
    return runtime.run(SPEC)
