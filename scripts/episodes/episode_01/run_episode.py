# episodes/episode_01/run_episode.py

from runtime.runtime import EpisodeRuntime
from episodes.episode_01.episode import get_spec

runtime = EpisodeRuntime("EPISODE_01")
result = runtime.run(get_spec())
